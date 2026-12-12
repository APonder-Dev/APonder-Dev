<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:4B0082,100:8A2BE2&height=190&section=header&text=Anthony%20Ponder&fontSize=46&fontColor=ffffff&desc=Minecraft%20Plugin%20Developer%20%C2%B7%20Software%20Engineer&descSize=18&descAlignY=72&animation=fadeIn" alt="Anthony Ponder, Minecraft plugin developer and software engineer" />
</p>

<p align="center">
  I build Minecraft server plugins and mods that hold up on live servers,<br/>
  and build security tools and backend platforms alongside them.
</p>

<p align="center">
  <a href="https://aponder.dev"><img src="https://img.shields.io/badge/Portfolio-aponder.dev-8A2BE2?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
  <a href="https://www.linkedin.com/in/aponderdev"><img src="https://img.shields.io/badge/LinkedIn-aponderdev-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://github.com/sponsors/APonder-Dev"><img src="https://img.shields.io/badge/Sponsor-GitHub-EA4AAA?style=for-the-badge&logo=githubsponsors&logoColor=white" alt="Sponsor on GitHub" /></a>
  <a href="mailto:anthony@aponder.dev"><img src="https://img.shields.io/badge/Email-anthony%40aponder.dev-4B0082?style=for-the-badge" alt="Email anthony@aponder.dev" /></a>
</p>

---

## 👋 About me

- 🧱 I write **Paper, Spigot and Folia plugins** and **Fabric client mods**, with support reaching from Minecraft 1.8.8 to the newest 26.x releases.
- 🎮 I build and maintain server systems for **DaylightSMP**, **Fallen Halo** and **AstroMC**. Much of that work is private, so this page shows what I can share publicly.
- 🛡️ I'm a software development and cybersecurity student, and I build defensive security tools alongside my plugin work.
- 🏢 Plugin work for clients and servers lives under [**FadedCloud-LLC**](https://github.com/FadedCloud-LLC).

---

## 📈 Engineering highlights

- ⚡ **CrateReloaded under load:** 5,000 reward claims written in 10 seconds with no server tick over 51 ms, and 20 reloads in a row with stable memory.
- 🔒 **No lost or doubled rewards:** each crate prize is saved before its animation starts and paid out exactly once, even if the player quits or the server crashes.
- 🧪 **Tested, not just compiled:** CrateReloaded is checked in CI against six Minecraft APIs (1.8.8 to 26.3) with about 100 test files, and SchemFoundry runs 116 unit tests plus self-tests on real servers.
- ♻️ **Recoverable by design:** SchemFoundry writes every build to a transaction journal, so a crash mid-placement can be rolled back cleanly.
- 📦 **Shipped like products:** pentool-kit is released to PyPI with a container image, and SentinelAudit ships versioned releases from CI.

**How I build:** test on real servers, run CI on every change, version every release, and document setup, security and known limits for each project.

---

## 🛠️ What I build

<table>
<tr>
<td valign="top" width="33%">

**⛏️ Minecraft servers**

- Paper, Spigot, Purpur and Folia plugins
- Fabric client-side mods
- One jar across many versions, 1.8.8 to 26.x
- GUIs, in-game editors and YAML-driven config
- SQLite and MySQL storage
- Developer APIs and events for other plugins
- Vault, PlaceholderAPI, WorldGuard, FAWE, Citizens and FactionsUUID hooks

</td>
<td valign="top" width="33%">

**🌐 Backend and web**

- REST APIs and background workers
- Authentication and admin dashboards
- Next.js, React and NestJS apps
- PostgreSQL, Prisma, Redis and BullMQ
- CMS-backed sites with contact forms
- Docker and GitHub Actions pipelines

</td>
<td valign="top" width="33%">

**🛡️ Security and infrastructure**

- Endpoint auditing and hardening reports
- Recon and self-audit tooling
- Linux and Windows Server administration
- VPS setup and Nginx reverse proxies
- Cloudflare DNS
- Logging and monitoring

</td>
</tr>
</table>

---

## ⛏️ Minecraft plugins and mods

| Project | What it does | Built with |
|---|---|---|
| [**CrateReloaded**](https://github.com/APonder-Dev/CrateReloaded) | Maintained modernization of the classic crate plugin. One jar for Paper, Spigot and Folia, Minecraft 1.8.8 to 26.x, with key, mystery and supply crates, animations, holograms, NPC crates and crash-safe reward claims. | Java · Paper · Folia · SQLite/MySQL |
| [**NovaRelics**](https://github.com/FadedCloud-LLC/NovaRelics) | Relic and custom item framework for Minecraft 1.20 to 26.4: 50 abilities, 28 triggers, auras, cooldowns and recipes, all set up in YAML or an in-game editor. | Java · Spigot · Paper |
| [**SchemFoundry**](https://github.com/APonder-Dev/SchemFoundry-MCPL) | Turns FastAsyncWorldEdit schematics into placeable blueprint items, with ghost previews, underground excavation, land-protection checks and crash-safe rollback. | Java · Paper · FAWE · WorldGuard |
| [**AstraControl**](https://github.com/FadedCloud-LLC/AstraControl) | Free in-game control center for owners and staff: server health, plugin status, error watching, maintenance mode and permission debugging. | Java · Paper · Folia |
| [**Unique Item Tracker**](https://github.com/APonder-Dev/ECC-UniqueItemTracker) | Client-side Fabric mod that tracks uniquely-IDed items: who holds them, where they've been and when you last saw them. Built for EcoCityCraft. | Java · Fabric |
| [**VMR Booklet**](https://github.com/APonder-Dev/ECC-VMRBooklet) | Client-side Fabric mod that tracks progress through EcoCityCraft's VMR Booklet event, with recipe lookups and Google Sheets sync. | Java · Fabric |
| [**MiniMOTD Generator**](https://github.com/APonder-Dev/MiniMOTD-Generator) | Browser tool for designing server MOTDs in MiniMessage, with a live preview styled like the multiplayer screen. | JavaScript |

## 🛡️ Security tools

| Project | What it does | Built with |
|---|---|---|
| [**SentinelAudit**](https://github.com/APonder-Dev/sentinel-audit) | Cross-platform endpoint audit tool that finds hardening gaps and produces structured reports, with a local web dashboard and scan comparison. | Python |
| [**pentool-kit**](https://github.com/APonder-Dev/pentool-kit) | Modular penetration-testing and self-audit toolkit for Kali and Windows: port scanning, web audit, DNS recon and vulnerability checks. Published on [PyPI](https://pypi.org/project/pentool-kit/). | Python |
| [**Firewall Simulator**](https://github.com/APonder-Dev/Firewall-Simulator) | Web app that evaluates packets against UFW/iptables-style rules and draws the packet flow. | Node.js · Express |

## 🌐 Web and tools

| Project | What it does | Built with |
|---|---|---|
| [**aponder.dev portfolio**](https://github.com/APonder-Dev/aponder-portfolio) | My portfolio site, with its own admin panel, content manager, blog engine and contact form. | Next.js · TypeScript · Prisma |
| [**Law firm website template**](https://github.com/APonder-Dev/lawfirm-startup-template) | Starter site for law firms with a visual CMS, English and Spanish, attorney profiles, validated contact forms and consent-gated analytics. | Next.js · Sanity · Tailwind CSS |
| [**Mendelian Inheritance Simulator**](https://github.com/APonder-Dev/Mendelian-Inheritance-Simulator) | Web app that predicts offspring traits such as blood type, eye color and height from Mendelian genetics. | HTML · CSS · JavaScript |

## 🚧 Currently building

These are early-stage platforms. The design and foundations are public, and features land in phases.

- [**ReleaseCenter**](https://github.com/APonder-Dev/ReleaseCenter): self-hosted platform for preparing, approving and publishing GitHub releases. *(Next.js, NestJS, PostgreSQL)*
- [**ExecutionGrid**](https://github.com/APonder-Dev/ExecutionGrid): distributed job scheduling and execution across a pool of workers. *(Go, PostgreSQL, NATS)*
- [**WorkflowCore**](https://github.com/APonder-Dev/WorkflowCore): event-driven workflow automation engine. *(TypeScript, NestJS, BullMQ)*
- [**FileDirector**](https://github.com/APonder-Dev/FileDirector): rule-based file organization with dry-run previews and rollback. *(C#)*

---

## 🧰 Tech I work with

<p align="center">
  <img src="https://skillicons.dev/icons?i=java,gradle,maven,python,typescript,javascript,nodejs,nextjs,react,nestjs,tailwindcss,golang,cs&perline=13" alt="Languages and frameworks" /><br/>
  <img src="https://skillicons.dev/icons?i=postgresql,mysql,sqlite,redis,prisma,docker,linux,nginx,cloudflare,githubactions,bash,powershell,git&perline=13" alt="Data, infrastructure and tooling" />
</p>

---

## 📊 GitHub activity

<p align="center">
  <img src="https://streak-stats.demolab.com?user=APonder-Dev&theme=tokyonight&hide_border=true&ring=8A2BE2&fire=8A2BE2&currStreakLabel=8A2BE2" alt="GitHub contribution streak for APonder-Dev" />
</p>

<p align="center">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=APonder-Dev&theme=tokyonight" height="170" alt="GitHub stats for APonder-Dev" />
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=APonder-Dev&theme=tokyonight&utcOffset=-6" height="170" alt="When APonder-Dev commits during the day" />
</p>

<p align="center">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=APonder-Dev&theme=tokyonight" height="170" alt="Public repositories by language" />
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/most-commit-language?username=APonder-Dev&theme=tokyonight" height="170" alt="Languages with the most commits" />
</p>

<p align="center">
  <img src="https://github-readme-activity-graph.vercel.app/graph?username=APonder-Dev&theme=tokyo-night&hide_border=true&area=true&color=c0caf5&line=8A2BE2&point=ffffff" alt="Contribution activity graph for APonder-Dev" />
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/APonder-Dev/APonder-Dev/output/github-snake-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/APonder-Dev/APonder-Dev/output/github-snake.svg" />
    <img src="https://raw.githubusercontent.com/APonder-Dev/APonder-Dev/output/github-snake.svg" alt="A snake eating the APonder-Dev contribution graph" />
  </picture>
</p>

---

## 🧭 What's next

- A reusable Paper plugin template with config, language files, commands, permissions and storage built in
- More free, open-source plugins in the Astra line, starting with [AstraControl](https://github.com/FadedCloud-LLC/AstraControl)
- Public write-ups from my cybersecurity lab and homelab work

---

## 📫 Let's work together

Need a custom plugin for your server, an older plugin brought up to date, or a hand with a project? I'd like to hear about it.

**The best way to reach me:** email [anthony@aponder.dev](mailto:anthony@aponder.dev), or find me on [LinkedIn](https://www.linkedin.com/in/aponderdev) and [aponder.dev](https://aponder.dev). If one of my projects helps your server, you can also [sponsor my work](https://github.com/sponsors/APonder-Dev).

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:4B0082,100:8A2BE2&height=110&section=footer" alt="" />
</p>
