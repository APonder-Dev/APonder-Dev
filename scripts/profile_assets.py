"""Build the profile's self-hosted SVG cards from public GitHub data.

Writes three theme-aware SVGs into the output folder:
  terminal.svg   animated terminal intro, with the most recently pushed project
  stats.svg      public repos, stars, forks and the newest release
  languages.svg  language mix across public, non-fork repos

Standard library only. Runs in GitHub Actions with the built-in GITHUB_TOKEN.
"""

import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from html import escape

API = "https://api.github.com"
USER = os.environ.get("PROFILE_USER", "APonder-Dev")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
SKIP = {USER.lower()}  # the profile repo itself

PURPLE = "#8A2BE2"
LANG_COLORS = {
    "Java": "#b07219", "Python": "#3572A5", "TypeScript": "#3178c6",
    "JavaScript": "#f1e05a", "Go": "#00ADD8", "C#": "#178600",
    "CSS": "#663399", "HTML": "#e34c26", "PHP": "#4F5D95",
    "Shell": "#89e051", "Batchfile": "#C1F12E", "PowerShell": "#012456",
    "Kotlin": "#A97BFF",
}

STYLE = """
<style>
  .bg { fill: #ffffff; stroke: #d0d7de; }
  .ink { fill: #1f2328; } .mut { fill: #59636e; } .acc { fill: %s; }
  .track { fill: #eaeef2; }
  text { font-family: 'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif; }
  .mono { font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace; }
  @media (prefers-color-scheme: dark) {
    .bg { fill: #0d1117; stroke: #30363d; }
    .ink { fill: #e6edf3; } .mut { fill: #9198a1; } .track { fill: #21262d; }
  }
</style>""" % PURPLE


def get(path):
    req = urllib.request.Request(API + path, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "profile-assets",
        **({"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}),
    })
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def fetch():
    repos, page = [], 1
    while True:
        batch = get(f"/users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    repos = [r for r in repos if not r["fork"] and not r["private"]
             and r["name"].lower() not in SKIP]
    langs = {}
    for r in repos:
        for name, size in get(f"/repos/{USER}/{r['name']}/languages").items():
            langs[name] = langs.get(name, 0) + size
    latest_release = None
    for r in sorted(repos, key=lambda r: r["pushed_at"], reverse=True)[:12]:
        try:
            rel = get(f"/repos/{USER}/{r['name']}/releases/latest")
        except Exception:
            continue
        stamp = rel.get("published_at") or ""
        if not latest_release or stamp > latest_release[2]:
            latest_release = (r["name"], rel.get("tag_name", ""), stamp)
    return repos, langs, latest_release


def ago(stamp, now):
    then = datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
    days = (now - then).days
    if days <= 0:
        return "today"
    if days == 1:
        return "yesterday"
    return f"{days} days ago"


def terminal(repos, now):
    newest = max(repos, key=lambda r: r["pushed_at"])
    flagships = "CrateReloaded  SchemFoundry  SentinelAudit  pentool-kit"
    lines = [
        ("$ whoami", "ink"),
        ("anthony ponder  ·  minecraft plugin developer & software engineer", "acc"),
        ("$ ls ~/flagships", "ink"),
        (flagships, "mut"),
        ("$ git log -1 --format='%s'", "ink"),
        (f"last push: {newest['name']} ({ago(newest['pushed_at'], now)})", "mut"),
    ]
    w, h, top, step, per = 760, 230, 70, 24, 0.9
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-label="Terminal intro for {USER}">', STYLE,
           f'<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10"/>',
           '<circle cx="22" cy="22" r="6" fill="#ff5f57"/>',
           '<circle cx="42" cy="22" r="6" fill="#febc2e"/>',
           '<circle cx="62" cy="22" r="6" fill="#28c840"/>',
           f'<text class="mut mono" x="{w/2}" y="27" font-size="12" text-anchor="middle">'
           f'{escape(USER.lower())}@github: ~</text>']
    for i, (text, cls) in enumerate(lines):
        y = top + i * step
        begin = i * per
        out.append(f'<clipPath id="c{i}"><rect x="24" y="{y-16}" height="22" width="0">'
                   f'<animate attributeName="width" begin="{begin}s" '
                   f'dur="{per*0.8}s" fill="freeze" calcMode="discrete" '
                   f'keyTimes="{";".join(f"{k/len(text):.3f}" for k in range(len(text)+1))}" '
                   f'values="{";".join(str(9*k+12) for k in range(len(text)+1))}"/></rect></clipPath>')
        out.append(f'<text class="{cls} mono" x="24" y="{y}" font-size="15" '
                   f'clip-path="url(#c{i})">{escape(text)}</text>')
    cy = top + len(lines) * step
    out.append(f'<rect class="acc" x="24" y="{cy-14}" width="9" height="17" opacity="0">'
               f'<animate attributeName="opacity" values="0;1;0" dur="1s" '
               f'begin="{len(lines)*per}s" repeatCount="indefinite"/></rect>')
    out.append("</svg>")
    return "\n".join(out)


def stats(repos, release):
    stars = sum(r["stargazers_count"] for r in repos)
    forks = sum(r["forks_count"] for r in repos)
    cells = [("Public projects", str(len(repos))), ("Stars", str(stars)), ("Forks", str(forks))]
    rel = f"{release[0]} {release[1]}" if release else "none yet"
    w, h = 400, 170
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-label="GitHub stats for {USER}">', STYLE,
           f'<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10"/>',
           '<text class="ink" x="24" y="38" font-size="18" font-weight="600">Public work</text>']
    for i, (label, value) in enumerate(cells):
        x = 24 + i * 125
        out.append(f'<text class="acc" x="{x}" y="88" font-size="30" font-weight="700">{escape(value)}</text>')
        out.append(f'<text class="mut" x="{x}" y="110" font-size="13">{escape(label)}</text>')
    out.append(f'<text class="mut" x="24" y="146" font-size="13">Newest release: '
               f'<tspan class="ink">{escape(rel)}</tspan></text>')
    out.append("</svg>")
    return "\n".join(out)


def languages(langs):
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: kv[1], reverse=True)[:8]
    w, h = 400, 60 + 18 * ((len(top) + 1) // 2) + 40
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-label="Languages across public projects">', STYLE,
           f'<rect class="bg" x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10"/>',
           '<text class="ink" x="24" y="38" font-size="18" font-weight="600">Languages</text>',
           f'<rect class="track" x="24" y="54" width="{w-48}" height="10" rx="5"/>']
    x, bar = 24.0, w - 48
    for name, size in top:
        seg = bar * size / total
        out.append(f'<rect x="{x:.1f}" y="54" width="{max(seg, 1):.1f}" height="10" '
                   f'fill="{LANG_COLORS.get(name, PURPLE)}"/>')
        x += seg
    for i, (name, size) in enumerate(top):
        cx = 24 + (i % 2) * 180
        cy = 92 + (i // 2) * 18
        out.append(f'<circle cx="{cx+5}" cy="{cy-4}" r="5" fill="{LANG_COLORS.get(name, PURPLE)}"/>')
        out.append(f'<text class="ink" x="{cx+16}" y="{cy}" font-size="13">{escape(name)} '
                   f'<tspan class="mut">{100*size/total:.1f}%</tspan></text>')
    out.append("</svg>")
    return "\n".join(out)


def main(outdir):
    repos, langs, release = fetch()
    if not repos:
        sys.exit("No public repositories found; leaving the old cards in place.")
    now = datetime.now(timezone.utc)
    os.makedirs(outdir, exist_ok=True)
    for name, svg in (("terminal.svg", terminal(repos, now)),
                      ("stats.svg", stats(repos, release)),
                      ("languages.svg", languages(langs))):
        with open(os.path.join(outdir, name), "w", encoding="utf-8") as f:
            f.write(svg)
        print("wrote", name)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "dist")
