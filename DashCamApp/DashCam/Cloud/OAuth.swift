import Foundation
import AuthenticationServices
import CryptoKit
import Security
import UIKit

// MARK: - Keychain

enum Keychain {
    private static let service = "DashCam"

    static func save(_ data: Data, key: String) {
        delete(key)
        let query: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrService as String: service,
            kSecAttrAccount as String: key,
            kSecValueData as String: data,
            // Readable while the phone is locked, so uploads keep going in the car.
            kSecAttrAccessible as String: kSecAttrAccessibleAfterFirstUnlock,
        ]
        SecItemAdd(query as CFDictionary, nil)
    }

    static func load(_ key: String) -> Data? {
        let query: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrService as String: service,
            kSecAttrAccount as String: key,
            kSecReturnData as String: true,
            kSecMatchLimit as String: kSecMatchLimitOne,
        ]
        var result: AnyObject?
        guard SecItemCopyMatching(query as CFDictionary, &result) == errSecSuccess else { return nil }
        return result as? Data
    }

    static func delete(_ key: String) {
        let query: [String: Any] = [
            kSecClass as String: kSecClassGenericPassword,
            kSecAttrService as String: service,
            kSecAttrAccount as String: key,
        ]
        SecItemDelete(query as CFDictionary)
    }
}

// MARK: - OAuth 2 with PKCE

struct OAuthTokens: Codable {
    var accessToken: String
    var refreshToken: String?
    var expiry: Date
}

struct OAuthSettings {
    var authURL: URL
    var tokenURL: URL
    var clientID: String
    var redirectURI: String
    var callbackScheme: String
    var scope: String
    var extraAuthParams: [String: String] = [:]
}

enum OAuthError: LocalizedError {
    case notConfigured, cancelled, failedToStart, badCallback, notSignedIn, server(String)
    var errorDescription: String? {
        switch self {
        case .notConfigured: return "This cloud service isn't set up in the app yet (missing client ID — see README)."
        case .cancelled: return "Sign-in was cancelled."
        case .failedToStart: return "Couldn't open the sign-in page."
        case .badCallback: return "Sign-in didn't return a code."
        case .notSignedIn: return "Not signed in."
        case .server(let text): return "Server said: \(text.prefix(300))"
        }
    }
}

/// Signs in with the system browser sheet and keeps tokens fresh. No passwords are stored by the app.
final class OAuthClient: NSObject, ASWebAuthenticationPresentationContextProviding {
    let settings: OAuthSettings
    private let keychainKey: String
    private var authSession: ASWebAuthenticationSession?

    init(settings: OAuthSettings, keychainKey: String) {
        self.settings = settings
        self.keychainKey = keychainKey
    }

    var isConfigured: Bool { !settings.clientID.isEmpty }
    var isSignedIn: Bool { Keychain.load(keychainKey) != nil }

    func signOut() { Keychain.delete(keychainKey) }

    func signIn() async throws {
        guard isConfigured else { throw OAuthError.notConfigured }
        let verifier = Self.randomString(64)
        let challenge = Data(SHA256.hash(data: Data(verifier.utf8))).base64URL
        let state = Self.randomString(24)

        var comps = URLComponents(url: settings.authURL, resolvingAgainstBaseURL: false)!
        var items = [
            URLQueryItem(name: "client_id", value: settings.clientID),
            URLQueryItem(name: "redirect_uri", value: settings.redirectURI),
            URLQueryItem(name: "response_type", value: "code"),
            URLQueryItem(name: "scope", value: settings.scope),
            URLQueryItem(name: "code_challenge", value: challenge),
            URLQueryItem(name: "code_challenge_method", value: "S256"),
            URLQueryItem(name: "state", value: state),
        ]
        items += settings.extraAuthParams.map { URLQueryItem(name: $0.key, value: $0.value) }
        comps.queryItems = items
        let authURL = comps.url!
        let scheme = settings.callbackScheme

        let callback: URL = try await withCheckedThrowingContinuation { cont in
            DispatchQueue.main.async {
                let session = ASWebAuthenticationSession(url: authURL, callbackURLScheme: scheme) { url, error in
                    if let url {
                        cont.resume(returning: url)
                    } else if let error = error as? ASWebAuthenticationSessionError, error.code == .canceledLogin {
                        cont.resume(throwing: OAuthError.cancelled)
                    } else {
                        cont.resume(throwing: error ?? OAuthError.cancelled)
                    }
                }
                session.presentationContextProvider = self
                self.authSession = session
                if !session.start() { cont.resume(throwing: OAuthError.failedToStart) }
            }
        }
        authSession = nil

        let query = URLComponents(url: callback, resolvingAgainstBaseURL: false)?.queryItems ?? []
        guard let code = query.first(where: { $0.name == "code" })?.value,
              query.first(where: { $0.name == "state" })?.value == state else {
            throw OAuthError.badCallback
        }
        let tokens = try await tokenRequest([
            "client_id": settings.clientID,
            "code": code,
            "code_verifier": verifier,
            "grant_type": "authorization_code",
            "redirect_uri": settings.redirectURI,
            "scope": settings.scope,
        ], previousRefresh: nil)
        store(tokens)
    }

    func validAccessToken() async throws -> String {
        guard let data = Keychain.load(keychainKey),
              let tokens = try? JSONDecoder().decode(OAuthTokens.self, from: data) else { throw OAuthError.notSignedIn }
        if tokens.expiry > Date().addingTimeInterval(120) { return tokens.accessToken }
        guard let refresh = tokens.refreshToken else { throw OAuthError.notSignedIn }
        let fresh = try await tokenRequest([
            "client_id": settings.clientID,
            "refresh_token": refresh,
            "grant_type": "refresh_token",
            "scope": settings.scope,
        ], previousRefresh: refresh)
        store(fresh)
        return fresh.accessToken
    }

    private func store(_ tokens: OAuthTokens) {
        if let data = try? JSONEncoder().encode(tokens) { Keychain.save(data, key: keychainKey) }
    }

    private func tokenRequest(_ params: [String: String], previousRefresh: String?) async throws -> OAuthTokens {
        var request = URLRequest(url: settings.tokenURL)
        request.httpMethod = "POST"
        request.setValue("application/x-www-form-urlencoded", forHTTPHeaderField: "Content-Type")
        request.httpBody = params.map { "\($0.key.formEncoded)=\($0.value.formEncoded)" }.joined(separator: "&").data(using: .utf8)
        let (data, response) = try await URLSession.shared.data(for: request)
        guard (response as? HTTPURLResponse)?.statusCode == 200 else {
            throw OAuthError.server(String(data: data, encoding: .utf8) ?? "error")
        }
        struct Reply: Decodable {
            let access_token: String
            let refresh_token: String?
            let expires_in: Double?
        }
        let reply = try JSONDecoder().decode(Reply.self, from: data)
        return OAuthTokens(accessToken: reply.access_token,
                           refreshToken: reply.refresh_token ?? previousRefresh,
                           expiry: Date().addingTimeInterval(reply.expires_in ?? 3600))
    }

    func presentationAnchor(for session: ASWebAuthenticationSession) -> ASPresentationAnchor {
        MainActor.assumeIsolated {
            let windows = UIApplication.shared.connectedScenes
                .compactMap { $0 as? UIWindowScene }
                .flatMap(\.windows)
            return windows.first(where: \.isKeyWindow) ?? windows.first ?? ASPresentationAnchor()
        }
    }

    private static func randomString(_ length: Int) -> String {
        let chars = Array("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-._~")
        return String((0..<length).map { _ in chars.randomElement()! })
    }
}

extension Data {
    var base64URL: String {
        base64EncodedString()
            .replacingOccurrences(of: "+", with: "-")
            .replacingOccurrences(of: "/", with: "_")
            .replacingOccurrences(of: "=", with: "")
    }
}

extension String {
    var formEncoded: String {
        var allowed = CharacterSet.alphanumerics
        allowed.insert(charactersIn: "-._~")
        return addingPercentEncoding(withAllowedCharacters: allowed) ?? self
    }
}
