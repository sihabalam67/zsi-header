"""Turn a folder of TrustMRR .md pages + discovery.json into scout.md blocks.
Usage: python3 -I scout_parse.py <download_dir> "<heading>" > block.md"""
import json, re, sys, os

D = sys.argv[1]
heading = sys.argv[2]
disc = json.load(open(os.path.join(D, "discovery.json")))["fastestGrowingStartups"]


def line(md, key):
    m = re.search(r"^- " + re.escape(key) + r":\s*(.*)$", md, re.M)
    return m.group(1).strip() if m else None


def section(md, name):
    m = re.search(r"^## " + re.escape(name) + r"\s*$(.*?)(?=^## |\Z)", md, re.M | re.S)
    return m.group(1) if m else ""


def money(s):
    return float(s.replace("$", "").replace(",", ""))


out = [f"## {heading}", "Source: https://trustmrr.com/api/ai/discovery → `fastestGrowingStartups` (25)", ""]
for s in disc:
    slug = s["slug"]
    p = os.path.join(D, slug + ".md")
    url = f"https://trustmrr.com/startup/{slug}"
    out.append(f"### {s['name']} (`{slug}`)")
    out.append(f"- TrustMRR: {url} · md: {url}.md")
    md = open(p, encoding="utf-8", errors="replace").read() if os.path.exists(p) else ""
    if not md.strip() or "## Revenue" not in md:
        out.append(f"- stealthMode: {str(s['stealthMode']).lower()}")
        out.append("- md page: did not open (or no Revenue section)")
        out.append("")
        continue
    md = md.split("## Discover More Startups")[0]
    site = line(md, "Website") or "none listed"
    site = re.sub(r"\[(.*?)\]\(.*?\)", r"\1", site)
    out.append(f"- Site: {site} | stealthMode: {str(s['stealthMode']).lower()}")
    ver = section(md, "Verification Sources")
    prov = line(ver, "Verified payment provider API source") or "not shown"
    extra = [k.strip("- ").strip() for k in ver.splitlines() if "expired" in k.lower()]
    synced = line(ver, "Revenue last synced") or "?"
    out.append(f"- Payment provider: {prov} | last synced {synced}" + (" | **" + "; ".join(extra) + "**" if extra else ""))
    rev = section(md, "Revenue")
    tbl = dict(re.findall(r"^\| (Last 24 hours|Last 7 days|Last 30 days|Last 3 months|Last 12 months|All time) \| (\$[\d,\.]+) \|", rev, re.M))
    order = ["Last 24 hours", "Last 7 days", "Last 30 days", "Last 3 months", "Last 12 months", "All time"]
    out.append("- Revenue section: " + " / ".join(f"{k.replace('Last ','')} {tbl.get(k,'?')}" for k in order))
    snap = line(rev, "Last 30 days revenue snapshot")
    t30 = tbl.get("Last 30 days")
    flag = ""
    if snap and t30 and abs(money(snap) - money(t30)) > max(1, 0.02 * money(snap)):
        flag = f" **MISMATCH** (Revenue table says {t30}; the table wins)"
    out.append(f"- Snapshot line: {snap or 'not shown'}{flag}")
    daily_part = rev.split("### Daily revenue")[1].split("###")[0] if "### Daily revenue" in rev else ""
    days = [(d, money(v)) for d, v in re.findall(r"^\| (\d{4}-\d\d-\d\d) \| (\$[\d,\.]+) \|", daily_part, re.M)]
    paid = [(d, v) for d, v in days if v > 0]
    tot = sum(v for _, v in paid)
    if paid:
        bd, bv = max(paid, key=lambda x: x[1])
        out.append(f"- Daily (last 30): paid days {len(paid)}/30 · biggest day ${bv:,.2f} on {bd} = {100*bv/tot:.0f}% of daily total")
    else:
        out.append("- Daily (last 30): paid days 0/30")
    monthly_part = rev.split("### Monthly revenue timeline")[1] if "### Monthly revenue timeline" in rev else ""
    months = re.findall(r"^\| (\d{4}-\d\d) \| (\$[\d,\.]+) \|", monthly_part, re.M)
    out.append("- Monthly timeline: " + (" · ".join(f"{m} {v}" for m, v in months[-4:]) or "not shown"))
    ms = section(md, "Metric Snapshots")
    out.append(f"- MRR / active subscriptions: {line(ms, 'Current MRR') or 'not shown'} / {line(ms, 'Current active subscriptions') or 'not shown'}")
    ins = section(md, "Startup Insights")
    out.append(f"- Pricing (founder text): {line(ins, 'Pricing model') or 'not shown'}")
    ch = line(section(md, "Distribution"), "Marketing channels")
    out.append(f"- Channels (TrustMRR): {re.sub(r'\[(.*?)\]\(.*?\)', r'\1', ch) if ch else 'empty'}")
    out.append(f"- Founder X followers: {line(md, 'X followers') or 'not shown'}")
    out.append("")
print("\n".join(out))
