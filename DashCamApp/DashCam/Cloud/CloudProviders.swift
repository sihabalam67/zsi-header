import Foundation

/// ─────────────────────────────────────────────────────────────────────────────
/// CLOUD SETUP: paste your own client IDs here (free; steps are in README.md).
/// ─────────────────────────────────────────────────────────────────────────────
enum CloudConfig {
    /// Google Cloud Console → Credentials → OAuth client ID → type "iOS".
    /// Looks like "1234567890-abcdefg.apps.googleusercontent.com".
    static let googleClientID = ""

    /// Microsoft Entra (Azure) → App registrations → Application (client) ID.
    static let microsoftClientID = ""
    /// Add "dashcam-auth://auth" as a "Mobile and desktop applications" redirect URI in that app registration.
    static let microsoftRedirectScheme = "dashcam-auth"
}

protocol CloudProvider {
    var name: String { get }
    var oauth: OAuthClient { get }
    func upload(fileURL: URL, name: String, mimeType: String, folder: String) async throws
}

enum CloudError: LocalizedError {
    case http(Int, String)
    var errorDescription: String? {
        switch self {
        case .http(let code, let body): return "Upload failed (\(code)): \(body.prefix(200))"
        }
    }
}

private func fileSize(_ url: URL) -> Int64 {
    (try? FileManager.default.attributesOfItem(atPath: url.path)[.size] as? NSNumber)?.int64Value ?? 0
}

private func check(_ response: URLResponse, _ data: Data, ok: Set<Int> = [200, 201]) throws {
    let code = (response as? HTTPURLResponse)?.statusCode ?? -1
    guard ok.contains(code) else { throw CloudError.http(code, String(data: data, encoding: .utf8) ?? "") }
}

// MARK: - Google Drive

final class GoogleDriveProvider: CloudProvider {
    let name = "Google Drive"
    let oauth: OAuthClient

    init() {
        let id = CloudConfig.googleClientID
        let scheme = "com.googleusercontent.apps." + id.replacingOccurrences(of: ".apps.googleusercontent.com", with: "")
        oauth = OAuthClient(settings: OAuthSettings(
            authURL: URL(string: "https://accounts.google.com/o/oauth2/v2/auth")!,
            tokenURL: URL(string: "https://oauth2.googleapis.com/token")!,
            clientID: id,
            redirectURI: scheme + ":/oauth2redirect",
            callbackScheme: scheme,
            // drive.file = the app can only see files it created. It can't read the rest of your Drive.
            scope: "https://www.googleapis.com/auth/drive.file",
            extraAuthParams: ["access_type": "offline", "prompt": "consent"]
        ), keychainKey: "google")
    }

    func upload(fileURL: URL, name: String, mimeType: String, folder: String) async throws {
        let token = try await oauth.validAccessToken()
        let folderID = try await folderID(named: folder, token: token)

        var start = URLRequest(url: URL(string: "https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable")!)
        start.httpMethod = "POST"
        start.setValue("Bearer \(token)", forHTTPHeaderField: "Authorization")
        start.setValue("application/json; charset=UTF-8", forHTTPHeaderField: "Content-Type")
        start.setValue(mimeType, forHTTPHeaderField: "X-Upload-Content-Type")
        start.setValue(String(fileSize(fileURL)), forHTTPHeaderField: "X-Upload-Content-Length")
        start.httpBody = try JSONSerialization.data(withJSONObject: ["name": name, "parents": [folderID]])
        let (startData, startResponse) = try await URLSession.shared.data(for: start)
        if (startResponse as? HTTPURLResponse)?.statusCode == 404 {
            UserDefaults.standard.removeObject(forKey: folderCacheKey(folder)) // folder was deleted; recreate next time
        }
        try check(startResponse, startData)
        guard let location = (startResponse as? HTTPURLResponse)?.value(forHTTPHeaderField: "Location"),
              let uploadURL = URL(string: location) else { throw CloudError.http(-1, "No upload URL") }

        var put = URLRequest(url: uploadURL)
        put.httpMethod = "PUT"
        put.setValue(mimeType, forHTTPHeaderField: "Content-Type")
        let (data, response) = try await URLSession.shared.upload(for: put, fromFile: fileURL)
        try check(response, data)
    }

    private func folderCacheKey(_ folder: String) -> String { "gdrive.folder.\(folder)" }

    private func folderID(named folder: String, token: String) async throws -> String {
        if let cached = UserDefaults.standard.string(forKey: folderCacheKey(folder)) { return cached }
        let escaped = folder.replacingOccurrences(of: "'", with: "\\'")
        var comps = URLComponents(string: "https://www.googleapis.com/drive/v3/files")!
        comps.queryItems = [
            URLQueryItem(name: "q", value: "name = '\(escaped)' and mimeType = 'application/vnd.google-apps.folder' and trashed = false"),
            URLQueryItem(name: "fields", value: "files(id)"),
            URLQueryItem(name: "spaces", value: "drive"),
        ]
        var search = URLRequest(url: comps.url!)
        search.setValue("Bearer \(token)", forHTTPHeaderField: "Authorization")
        let (data, response) = try await URLSession.shared.data(for: search)
        try check(response, data)
        struct Files: Decodable { struct F: Decodable { let id: String }; let files: [F] }
        if let id = try JSONDecoder().decode(Files.self, from: data).files.first?.id {
            UserDefaults.standard.set(id, forKey: folderCacheKey(folder))
            return id
        }

        var create = URLRequest(url: URL(string: "https://www.googleapis.com/drive/v3/files")!)
        create.httpMethod = "POST"
        create.setValue("Bearer \(token)", forHTTPHeaderField: "Authorization")
        create.setValue("application/json", forHTTPHeaderField: "Content-Type")
        create.httpBody = try JSONSerialization.data(withJSONObject: ["name": folder, "mimeType": "application/vnd.google-apps.folder"])
        let (createData, createResponse) = try await URLSession.shared.data(for: create)
        try check(createResponse, createData)
        struct Created: Decodable { let id: String }
        let id = try JSONDecoder().decode(Created.self, from: createData).id
        UserDefaults.standard.set(id, forKey: folderCacheKey(folder))
        return id
    }
}

// MARK: - OneDrive

final class OneDriveProvider: CloudProvider {
    let name = "OneDrive"
    let oauth: OAuthClient

    init() {
        let scheme = CloudConfig.microsoftRedirectScheme
        oauth = OAuthClient(settings: OAuthSettings(
            authURL: URL(string: "https://login.microsoftonline.com/common/oauth2/v2.0/authorize")!,
            tokenURL: URL(string: "https://login.microsoftonline.com/common/oauth2/v2.0/token")!,
            clientID: CloudConfig.microsoftClientID,
            redirectURI: scheme + "://auth",
            callbackScheme: scheme,
            scope: "offline_access Files.ReadWrite User.Read"
        ), keychainKey: "onedrive")
    }

    func upload(fileURL: URL, name: String, mimeType: String, folder: String) async throws {
        let token = try await oauth.validAccessToken()
        let path = "\(folder)/\(name)".addingPercentEncoding(withAllowedCharacters: .urlPathAllowed) ?? name
        var create = URLRequest(url: URL(string: "https://graph.microsoft.com/v1.0/me/drive/root:/\(path):/createUploadSession")!)
        create.httpMethod = "POST"
        create.setValue("Bearer \(token)", forHTTPHeaderField: "Authorization")
        create.setValue("application/json", forHTTPHeaderField: "Content-Type")
        create.httpBody = try JSONSerialization.data(withJSONObject: ["item": ["@microsoft.graph.conflictBehavior": "rename"]])
        let (createData, createResponse) = try await URLSession.shared.data(for: create)
        try check(createResponse, createData)
        struct Session: Decodable { let uploadUrl: String }
        guard let uploadURL = URL(string: try JSONDecoder().decode(Session.self, from: createData).uploadUrl) else {
            throw CloudError.http(-1, "No upload URL")
        }

        // OneDrive takes big files in pieces; each piece must be a multiple of 320 KB.
        let total = fileSize(fileURL)
        let chunkSize = 320 * 1024 * 32 // 10 MB
        let handle = try FileHandle(forReadingFrom: fileURL)
        defer { try? handle.close() }
        var offset: Int64 = 0
        while offset < total {
            try handle.seek(toOffset: UInt64(offset))
            guard let chunk = try handle.read(upToCount: chunkSize), !chunk.isEmpty else { break }
            let end = offset + Int64(chunk.count) - 1
            var put = URLRequest(url: uploadURL)
            put.httpMethod = "PUT"
            put.setValue("bytes \(offset)-\(end)/\(total)", forHTTPHeaderField: "Content-Range")
            put.setValue(String(chunk.count), forHTTPHeaderField: "Content-Length")
            let (data, response) = try await URLSession.shared.upload(for: put, from: chunk)
            try check(response, data, ok: [200, 201, 202])
            offset = end + 1
        }
    }
}
