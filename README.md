<p align="center">
  <img src="assets/readme/hero.svg" alt="shironigun: a Claude Code plugin marketplace for testing, releasing and explaining software, and showing your work" width="100%">
</p>

<p align="center">
  <a href="#the-catalog"><img alt="11 plugins" src="https://img.shields.io/badge/plugins-11-7c9cff?style=for-the-badge"></a>
  <a href="https://code.claude.com/docs/en/plugins/overview"><img alt="Claude Code plugin marketplace" src="https://img.shields.io/badge/Claude%20Code-plugin%20marketplace-0b1020?style=for-the-badge"></a>
  <a href="#trust--safety"><img alt="No secrets in the repo" src="https://img.shields.io/badge/secrets%20in%20repo-none-2dd4bf?style=for-the-badge"></a>
  <a href="#trust--safety"><img alt="Human-gated writes" src="https://img.shields.io/badge/tracker%20writes-human--gated-fbbf24?style=for-the-badge"></a>
</p>

<p align="center">
  <a href="https://github.com/shironigun/marketplace/actions/workflows/validate.yml"><img alt="Validate" src="https://github.com/shironigun/marketplace/actions/workflows/validate.yml/badge.svg?branch=main"></a>
  <a href="#engineering-standards"><img alt="41 skills" src="https://img.shields.io/badge/skills-41-7c9cff"></a>
  <a href="SECURITY.md"><img alt="Private vulnerability reporting" src="https://img.shields.io/badge/security-private%20reporting-2dd4bf"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-c7d0e6"></a>
</p>

<p align="center">
  <a href="#the-catalog"><b>Catalog</b></a> ·
  <a href="#which-plugin-for-which-job"><b>Which plugin?</b></a> ·
  <a href="#quick-start"><b>Quick start</b></a> ·
  <a href="#install"><b>Install</b></a> ·
  <a href="#trust--safety"><b>Trust &amp; safety</b></a> ·
  <a href="#how-the-marketplace-is-built"><b>Architecture</b></a> ·
  <a href="#maturity-and-roadmap"><b>Roadmap</b></a> ·
  <a href="#contributing"><b>Contributing</b></a> ·
  <a href="#security"><b>Security</b></a>
</p>

A [Claude Code](https://code.claude.com/docs/en/plugins/overview) **plugin marketplace**: a curated set of
plugins (skills, agents, commands and MCP servers) for the work around shipping software. **Test it**, track
what broke, **ship it** with release notes customers read, and **explain it** with pages, guides and films. Then
**show it**: a LinkedIn profile built from your own record. Install them into Claude Code in the terminal,
the Claude desktop app, or the VS Code extension.

The flagship is **[qa-engineering](plugins/qa-engineering/)**: one AI orchestrator for the whole QA loop
(analyze a story → author and approve test cases → publish them to a Test Plan/Suite → generate API + UI
automation → turn a failing run into a filed bug) with **a human gate at every tracker write**.

> **Marketplace name:** `shironigun` · **Source:** `shironigun/marketplace` (this repo)
> When you install a plugin you refer to it as **`<plugin>@shironigun`** (the `@` uses the marketplace's
> registered name, not the GitHub path).

## Why teams use it

| | |
|---|---|
| **You stay in control** | Nothing is created, filed or published in your tracker until you confirm a preview. Research is read-only. |
| **No secrets in the repo** | Sign-in is an interactive browser sign-in. Your product details live in your own git-ignored files. |
| **Built from real work** | Every plugin came out of a real QA, release or documentation workflow and keeps the lessons from its reviews. |
| **Install only what you need** | Each plugin stands alone. Pick one job, or take the whole QA loop. |

---

## The catalog

Select a card to open that plugin's folder and its README.

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="plugins/qa-engineering/"><img src="assets/readme/cards/qa-engineering.svg" alt="qa-engineering: the whole QA loop in one orchestrator" width="100%"></a>
      <br><b><a href="plugins/qa-engineering/">qa-engineering</a></b>: the flagship. Story → cases → publish → automate → run → bug, human-gated, and it teaches and reviews the framework too.
      <br><code>claude plugin install qa-engineering@shironigun</code>
    </td>
    <td width="50%" valign="top">
      <a href="plugins/qa-toolkit/"><img src="assets/readme/cards/qa-toolkit.svg" alt="qa-toolkit: light QA building blocks" width="100%"></a>
      <br><b><a href="plugins/qa-toolkit/">qa-toolkit</a></b>: à-la-carte QA jobs. API cases, UI cases, a failure turned into a bug, cases pushed to your tracker.
      <br><code>claude plugin install qa-toolkit@shironigun</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="plugins/api-testing/"><img src="assets/readme/cards/api-testing.svg" alt="api-testing: API cases and Playwright specs, both ways" width="100%"></a>
      <br><b><a href="plugins/api-testing/">api-testing</a></b>: contract, endpoint and workflow cases, runnable Playwright + TypeScript + zod specs, and review-ready bug drafts.
      <br><code>claude plugin install api-testing@shironigun</code>
    </td>
    <td width="50%" valign="top">
      <a href="plugins/ui-testing/"><img src="assets/readme/cards/ui-testing.svg" alt="ui-testing: UI test cases and Playwright UI specs" width="100%"></a>
      <br><b><a href="plugins/ui-testing/">ui-testing</a></b>: click-by-click UI cases created as Azure DevOps Test Cases, and runnable Playwright UI specs.
      <br><code>claude plugin install ui-testing@shironigun</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="plugins/bug-suite/"><img src="assets/readme/cards/bug-suite.svg" alt="bug-suite: bugs, defects and comments in house style" width="100%"></a>
      <br><b><a href="plugins/bug-suite/">bug-suite</a></b>: files story and regression Bugs, production Defects and ticket comments in a defined house style.
      <br><code>claude plugin install bug-suite@shironigun</code>
    </td>
    <td width="50%" valign="top">
      <a href="plugins/release-notes-suite/"><img src="assets/readme/cards/release-notes-suite.svg" alt="release-notes-suite: from what shipped to what customers read" width="100%"></a>
      <br><b><a href="plugins/release-notes-suite/">release-notes-suite</a></b>: harvest everything that shipped (tracked or not), then write short, benefit-led release notes.
      <br><code>claude plugin install release-notes-suite@shironigun</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="plugins/feature-explainer/"><img src="assets/readme/cards/feature-explainer.svg" alt="feature-explainer: a visual explainer page for any reader" width="100%"></a>
      <br><b><a href="plugins/feature-explainer/">feature-explainer</a></b>: name a feature and a reader; get a researched, visual explainer page for product, QA, design, dev or sales.
      <br><code>claude plugin install feature-explainer@shironigun</code>
    </td>
    <td width="50%" valign="top">
      <a href="plugins/how-to-guides/"><img src="assets/readme/cards/how-to-guides.svg" alt="how-to-guides: customer how-to guides as branded PDFs" width="100%"></a>
      <br><b><a href="plugins/how-to-guides/">how-to-guides</a></b>: complete customer guides for one feature, written to a standard and built as a PDF in your own brand.
      <br><code>claude plugin install how-to-guides@shironigun</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="plugins/design-intelligence/"><img src="assets/readme/cards/design-intelligence.svg" alt="design-intelligence: from a Figma screen to compliant MUI code" width="100%"></a>
      <br><b><a href="plugins/design-intelligence/">design-intelligence</a></b>: analyse a Figma screen, build it in MUI to your design system, and review it until it passes.
      <br><code>claude plugin install design-intelligence@shironigun</code>
    </td>
    <td width="50%" valign="top">
      <a href="plugins/standout/"><img src="assets/readme/cards/standout.svg" alt="standout: a LinkedIn revamp built from facts you can back" width="100%"></a>
      <br><b><a href="plugins/standout/">standout</a></b>: your exports, certificates and AI chats into a sourced fact ledger, then a full profile revamp you paste in yourself.
      <br><code>claude plugin install standout@shironigun</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="plugins/screenplay/"><img src="assets/readme/cards/screenplay.svg" alt="screenplay: films of your web app, made from its own code" width="100%"></a>
      <br><b><a href="plugins/screenplay/">screenplay</a></b>: promos, walkthroughs and how-tos of your web app, rebuilt from its code with demo data, one film per brand, every frame checked.
      <br><code>claude plugin install screenplay@shironigun</code>
    </td>
    <td width="50%" valign="top"></td>
  </tr>
</table>

### At a glance

| Plugin | Category | Skills | What it writes | Setup | Product-neutral |
|---|---|---|---|---|---|
| [qa-engineering](plugins/qa-engineering/) | Testing | 16 skills, 4 agents, 9 commands | Test Cases, suites and bugs in Azure DevOps, each after your OK; framework code in your repo | Claude Code 2.1.293+; set `ADO_ORG`; interactive sign-in | Yes |
| [qa-toolkit](plugins/qa-toolkit/) | Testing | 4 | Cases and bug drafts in the session; Test Cases in your tracker (Azure DevOps, Jira, Linear and more) | A tracker connector, only to push cases | Yes |
| [api-testing](plugins/api-testing/) | Testing | 2 | Cases in the session; spec files and bug drafts in your `automation/` folder | None | Yes (local profile) |
| [ui-testing](plugins/ui-testing/) | Testing | 2 | Test Case work items (`buggy`, after your OK); UI specs in your `automation/` folder | Set `ADO_ORG`; browser sign-in, for `buggy` only | Yes (local profile) |
| [bug-suite](plugins/bug-suite/) | Bug tracking | 3 | Bugs, Defects and comments in Azure DevOps | Set `ADO_ORG`; browser sign-in | Yes (local profile) |
| [release-notes-suite](plugins/release-notes-suite/) | Release management | 2 | An inventory and release-note drafts in the session; a local profile after you confirm | An Azure DevOps connection to harvest tickets | Yes (local profile) |
| [feature-explainer](plugins/feature-explainer/) | Documentation | 1 | A private artifact page you choose to share | Node.js, Python 3 | Yes |
| [how-to-guides](plugins/how-to-guides/) | Documentation | 1 | A PDF guide on your machine | Node.js 18+ (`npm ci` once), Chrome | Yes |
| [design-intelligence](plugins/design-intelligence/) | Design | 6 skills, 1 agent | MUI code in your project; a Figma screen only when you ask | Node.js, Python 3; optional `ADO_ORG` | Yes (local overlay) |
| [standout](plugins/standout/) | Career | 1 | A fact ledger and a profile draft in a folder you choose; you paste into LinkedIn | Node.js 18+ | Yes |
| [screenplay](plugins/screenplay/) | Video | 3 skills, 5 agents, 9 commands | Private Motion films on your Claude account; its notes under `~/.screenplay`, never in your app's repo | Node.js 20+, the Motion artifact type; Chrome or Edge to check films | Yes |

**Product-neutral** plugins ship no product data and work on any product: your tracker, product and brand
live in your own config. **Local profile** plugins discover your org's facts once, read-only, and save them
to `.claude/workspace-profile.json` in your project only after you confirm. **House styles** (titles,
repro format, voice) follow one QA team's conventions; retarget them in each skill's `references/` folder.

## See it in action

Every plugin has a picture of one real job: what you ask on the left, what you get back on the right.
Here is the flagship. The rest are under [The plugins in detail](#the-plugins-in-detail), and at the top of each plugin's README.

<p align="center"><a href="plugins/qa-engineering/"><img src="assets/readme/usecases/qa-engineering.svg" alt="qa-engineering in action: what you ask and what you get" width="100%"></a></p>

---

## Which plugin for which job

<p align="center">
  <img src="assets/readme/map.svg" alt="Which plugin for which job: Test it, Track it, Ship it, Design and explain it, Show it" width="100%">
</p>

- **Building QA from scratch, or want one front door?** Start with **[qa-engineering](plugins/qa-engineering/)** and type `/qa`.
- **Need one QA job done, no setup?** **[qa-toolkit](plugins/qa-toolkit/)**, or **[api-testing](plugins/api-testing/)** and **[ui-testing](plugins/ui-testing/)** for scripts.
- **Filing what broke in a team's house style?** **[bug-suite](plugins/bug-suite/)**.
- **Telling customers what shipped?** **[release-notes-suite](plugins/release-notes-suite/)**.
- **Explaining a feature?** A page for your team: **[feature-explainer](plugins/feature-explainer/)**. A PDF for your customers: **[how-to-guides](plugins/how-to-guides/)**.
- **Turning a Figma screen into code that follows your design system?** **[design-intelligence](plugins/design-intelligence/)**.
- **Showing your own work?** A LinkedIn profile built from facts you can back: **[standout](plugins/standout/)**.
- **Showing a feature in a promo, walkthrough or how-to video?** **[screenplay](plugins/screenplay/)**.

## How it works

<p align="center">
  <img src="assets/readme/how-it-works.svg" alt="From marketplace to your session in four steps" width="100%">
</p>

- **Add the marketplace.** Claude Code clones this repository once and lists its plugins.
- **Install a plugin.** Pick only what you need, for you, for a project or for one folder.
- **Run a skill.** In a session, skills appear as `/plugin:skill`, alongside the plugin's agents, commands and MCP servers.
- **Approve each write.** There are no secrets in the repository: you sign in yourself, and every tracker write waits for your OK.

---

## Quick start

```bash
# 1. Add this marketplace (clones the repo into Claude Code)
claude plugin marketplace add shironigun/marketplace

# 2. Install a plugin — e.g. the flagship
claude plugin install qa-engineering@shironigun

# 3. Start (or restart) a Claude Code session, then use it
#    In a session, its skills appear as /qa-engineering:<skill>
```

New skills/agents load at the start of a session. If you installed mid-session, run `/reload-plugins` or
start a new session.

---

## Install

### A. Claude Code CLI (terminal)

```bash
# add the marketplace (pin a branch/tag with shironigun/marketplace#<ref> if you want)
claude plugin marketplace add shironigun/marketplace

# install one or more plugins (default scope: user — just you, on this machine)
claude plugin install qa-engineering@shironigun
claude plugin install qa-toolkit@shironigun

# verify
claude plugin marketplace list          # shows "shironigun"
claude plugin list                       # shows installed plugins + enabled status
claude plugin details qa-engineering@shironigun   # lists its skills, agents, MCP servers
```

Manage them:

```bash
claude plugin disable qa-engineering@shironigun
claude plugin enable  qa-engineering@shironigun
claude plugin update  qa-engineering@shironigun     # after: claude plugin marketplace update shironigun
claude plugin uninstall qa-engineering@shironigun
claude plugin marketplace remove shironigun          # removes the marketplace + its installed plugins
```

**Scope:** add `--scope project` to an install to write the enable entry into the repo's committed
`.claude/settings.json` (so collaborators can install it too); `--scope local` keeps it to this repo for
just you. Default is `--scope user`.

**In a running session** the same operations are available as slash commands:

```
/plugin marketplace add shironigun/marketplace
/plugin install qa-engineering@shironigun
/reload-plugins
/plugin                    # opens the panel: Discover · Installed · Marketplaces · Errors
```

`/plugin install …` opens the plugin's details and asks you to pick a scope (user / project / local) before
it installs.

<details>
<summary><b>B. Claude desktop app (Code tab)</b></summary>

The desktop plugin browser installs **from marketplaces you've already added**, so add this marketplace once
from a terminal (step A above) — there is no documented GUI form for *adding* a marketplace. Then, in a
**local** session (not a cloud session):

1. Click the **+** button next to the prompt box → **Plugins**.
2. **Add plugin** → pick `qa-engineering` (or any plugin) from the list → choose a scope (your account /
   this project / local-only).
3. Manage or remove later via **+** → **Plugins** → **Manage plugins**.
4. If new skills don't show up, type `/reload-plugins` in the prompt box, or start a new session.

> Plugins are not available in cloud or WSL sessions; use a native local session. (In the **VS Code**
> extension you can do everything from the prompt box: type `/plugins` → **Marketplaces** tab to add this
> marketplace, then the **Plugins** tab to install.)

</details>

<details>
<summary><b>C. From a local clone (offline / development)</b></summary>

```bash
git clone https://github.com/shironigun/marketplace.git
claude plugin marketplace add ./marketplace            # a folder containing .claude-plugin/marketplace.json
claude plugin install qa-engineering@shironigun
```

A local-path marketplace is read in place (not copied). After you `git pull`, run `/reload-plugins` or start
a new session. Don't add both the GitHub copy and a local copy at once — both register as `shironigun`;
remove one first (`claude plugin marketplace remove shironigun`).

</details>

---

## The plugins in detail

Each heading links to the plugin's folder, where its README has the full guide.

### [qa-engineering](plugins/qa-engineering/) — the flagship

**One orchestrator for the entire QA loop**, keeping you in control at every tracker write. You bring intent
and context; it routes to the engine that owns the work:

| You say… | It runs |
|---|---|
| "Analyze story #1234" | **story-intelligence** — reads the ADO work-item graph → understanding + open gaps (read-only) |
| "Create test cases" | **author-api-cases / author-ui-cases** — house-style cases + an explicit approval gate |
| "Push these to ADO" | **ado-publish** — pick Test Plan/Suite → dry-run → **confirm** → create + add-to-suite + link |
| "Automate these cases" | **automation-engine** — approved/ADO cases → Playwright + TS specs, reusing the framework standards |
| "Turn this red run into a bug" | **failure-to-bug** — investigate an API/UI failure (trace/screenshot) → classify → **gated** bug file |
| "Build a framework brick by brick" | **scan-and-confirm → kit-builder** — a guided API+UI framework build, phase by phase |
| "Teach me automation" / "review my framework" | **automation-tutor** / **framework-reviewer** |

- **Human-gated:** nothing is created or filed in your tracker until you confirm a preview — it never
  auto-pushes cases or bugs.
- **Product-neutral & self-contained:** ships no product data; your tracker, product, voice, auth and URLs
  live in a git-ignored `house-profile.json` + `.env` in your own framework folder.
- **Ships two MCP servers** (Playwright + Azure DevOps), version-pinned; both sign in locally, no tokens in
  the repo.

Start it by invoking the **`qa-orchestrator`** agent and saying what you want, or invoke a skill directly
(e.g. `kit-builder` for the build). See [its README](plugins/qa-engineering/) and
[`docs/`](plugins/qa-engineering/docs/) for the full map, and the
[end-to-end rehearsal](plugins/qa-engineering/docs/enhancement/end-to-end-rehearsal.md) for a trace of the whole loop.
A QA department has run it live on their own products and projects
([verification](plugins/qa-engineering/docs/verification.md#live-use-november-2026)).

<p align="center"><a href="plugins/qa-engineering/"><img src="assets/readme/usecases/qa-engineering.svg" alt="qa-engineering in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/qa-engineering.svg" alt="How qa-engineering works" width="100%"></p>

### [qa-toolkit](plugins/qa-toolkit/)

Product-neutral QA building blocks: generate API and UI test cases, convert test failures into bugs, and
push them to your tracker. The lightweight, à-la-carte alternative to `qa-engineering`'s full orchestration.

<p align="center"><a href="plugins/qa-toolkit/"><img src="assets/readme/usecases/qa-toolkit.svg" alt="qa-toolkit in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/qa-toolkit.svg" alt="How qa-toolkit works" width="100%"></p>

### [api-testing](plugins/api-testing/)

`api-tester` authors contract / endpoint / workflow API cases and generates runnable Playwright + TypeScript
specs (forward from cases, or reverse from existing specs); `api-bugger` triages a failed API test and drafts
a review-ready bug. Product-neutral: it works on any HTTP API, with your conventions in a local profile.

<p align="center"><a href="plugins/api-testing/"><img src="assets/readme/usecases/api-testing.svg" alt="api-testing in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/api-testing.svg" alt="How api-testing works" width="100%"></p>

### [ui-testing](plugins/ui-testing/)

`buggy` writes ADO Test Case work items in a house style; `tester` authors UI cases and generates runnable
Playwright + TypeScript UI specs (forward and reverse). Product-neutral: it works on any web product, with
your conventions in a local profile.

<p align="center"><a href="plugins/ui-testing/"><img src="assets/readme/usecases/ui-testing.svg" alt="ui-testing in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/ui-testing.svg" alt="How ui-testing works" width="100%"></p>

### [bug-suite](plugins/bug-suite/)

Files **Bugs** (against stories / regression) and **Defects** (production) and writes ticket comments on your
Azure DevOps project, in a defined QA house style. Your boards and fields are discovered once into a local profile.

<p align="center"><a href="plugins/bug-suite/"><img src="assets/readme/usecases/bug-suite.svg" alt="bug-suite in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/bug-suite.svg" alt="How bug-suite works" width="100%"></p>

### [release-notes-suite](plugins/release-notes-suite/)

A two-stage release pipeline: **harvester** builds the complete engineering release inventory (every shipped
story/defect across boards, plus non-ticketed PR/commit deployments); **releaser** turns that inventory (or a
technical draft) into audience-facing release notes, one variant per client-facing brand.

<p align="center"><a href="plugins/release-notes-suite/"><img src="assets/readme/usecases/release-notes-suite.svg" alt="release-notes-suite in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/release-notes-suite.svg" alt="How release-notes-suite works" width="100%"></p>

### [feature-explainer](plugins/feature-explainer/)

Give one line of direction ("explain the refund flow") and **feature-explainer** researches the feature
read-only (code, branches, tickets, docs, live calls when you allow them), then publishes a multi-page
artifact for the reader you name: product, QA, design, development, sales/operations or everyone. Each
edition leads with what that reader needs (journeys and decisions, testable rules, screens and states,
architecture and contract, or a customer-facing overview) as pictures, with the right detail collapsed or
left out, and an audience-aware lint checks it before it is built. Bundles a drawing kit, a build script and
layout checks.

<p align="center"><a href="plugins/feature-explainer/"><img src="assets/readme/usecases/feature-explainer.svg" alt="feature-explainer in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/feature-explainer.svg" alt="How feature-explainer works" width="100%"></p>

<p align="center"><a href="plugins/feature-explainer/"><img src="assets/readme/previews/feature-explainer.png" alt="An example explainer page for a made-up feature: the journey from customer message to agent reply" width="85%"></a></p>

### [how-to-guides](plugins/how-to-guides/)

Name a feature and **how-to-guide** writes the complete customer guide for it: what it does, how it works,
every task as checked steps, the questions readers ask and what to do when something goes wrong. It learns
the feature from the code and the app (read-only), keeps lists of open questions, change requests and bugs
for product, and builds a branded PDF from Markdown with checks against the standard. Your logo, colours,
font and house rules live in your own `howto-brand.json`, never in the plugin.

<p align="center"><a href="plugins/how-to-guides/"><img src="assets/readme/usecases/how-to-guides.svg" alt="how-to-guides in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/how-to-guides.svg" alt="How how-to-guides works" width="100%"></p>

<p align="center"><a href="plugins/how-to-guides/"><img src="assets/readme/previews/how-to-guides.png" alt="Three pages of an example guide for a made-up feature: the cover, the summary and contents, and numbered steps" width="85%"></a></p>

### [design-intelligence](plugins/design-intelligence/)

Turns a Figma screen into a compliant MUI implementation and reviews it against your organisation's design
system, repeating the review until it passes. One steward agent picks the skills and their order. Your real
design system (tokens, typography, icon map, rules) lives in a local, git-ignored overlay in your project;
the plugin ships only labelled examples. Co-authored by Ayesha Imtiaz and shironigun.

<p align="center"><a href="plugins/design-intelligence/"><img src="assets/readme/usecases/design-intelligence.svg" alt="design-intelligence in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/design-intelligence.svg" alt="How design-intelligence works" width="100%"></p>

### [standout](plugins/standout/)

Say "revamp my LinkedIn" and **standout** builds the profile from the person's own record. It reads
the LinkedIn data export (or Save to PDF), certificates and documents, and ChatGPT or Claude data exports,
with a copy-paste extraction prompt for any other chat. Every claim goes into a fact ledger with its source
and a status (CONFIRMED, UNCONFIRMED or PLANNED); an interview closes the gaps; then it drafts the headline,
About, Experience, Featured, Projects, Certifications, Skills and a banner brief in one house style. A check
traces every number to a confirmed fact and enforces LinkedIn's limits. Two gates: facts before drafting,
each section before it is final. It never logs in to or automates LinkedIn; the user pastes.

<p align="center"><a href="plugins/standout/"><img src="assets/readme/usecases/standout.svg" alt="standout in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/standout.svg" alt="How standout works" width="100%"></p>

### [screenplay](plugins/screenplay/)

Name a feature, a module or a flow of your web app and a format (promo, walkthrough, trailer, teaser, release
highlight, store preview or how-to), and **screenplay** makes the film from the app's code alone. It learns
every brand's logos, colours and fonts, maps the screens and traces them to the backend into a truth ledger, so
no caption claims what the app cannot do. You choose the look and pace and approve the storyboard; it rebuilds
the screens from the code with demo data, never running the app, and builds one Motion film per brand. Every
frame is rendered in your own browser and checked against fixed film rules, three reviewers vote on the cut, and
your comments on the film fix its source.

<p align="center"><a href="plugins/screenplay/"><img src="assets/readme/usecases/screenplay.svg" alt="screenplay in action: what you ask and what you get" width="100%"></a></p>

<p align="center"><img src="assets/readme/diagrams/screenplay.svg" alt="How screenplay works" width="100%"></p>

---

### Requirements (MCP servers) — all self-contained, no secrets

Every plugin is self-contained. Seven need **no MCP server**: `qa-toolkit`, `api-testing`, `release-notes-suite`,
`feature-explainer`, `how-to-guides`, `standout` and `screenplay`. Some of those still use a local runtime or
connection:

- `how-to-guides` builds PDFs with Node.js 18+ and Chrome (`npm ci` once in its scripts folder; Python with
  Pillow only for screenshot callouts).
- `feature-explainer` uses Node.js and Python 3, and publishes through the Artifact tool; its pages load
  IBM Plex from Google Fonts.
- `standout` needs Node.js 18+.
- `screenplay` needs Node.js 20+ and the Motion artifact type, and keeps what it learns under `~/.screenplay`.
- `release-notes-suite` reads your tracker through an Azure DevOps connection when it harvests shipped work.

The plugins that talk to other tools **bundle their own MCP servers** (in the plugin's `.mcp.json`), so
there's no manual MCP config. **No PAT or token is committed or required**: every server signs in with
your own browser session, and no org is hardcoded.

| Server | Pinned to | Bundled in | You set |
|---|---|---|---|
| Azure DevOps (Microsoft's official server) | `@azure-devops/mcp@2.11.0` | bug-suite, ui-testing, qa-engineering, design-intelligence | `ADO_ORG` (your org's short name) in the shell that launches Claude Code |
| Playwright | `@playwright/mcp@0.0.86` | qa-engineering | nothing |
| Figma (hosted, via the `mcp-remote` bridge) | `mcp-remote@0.16.7` → `https://mcp.figma.com/mcp` | design-intelligence | nothing; browser sign-in |
| MUI docs | `@mui/mcp@0.1.10` | design-intelligence | nothing (`MUI_RECIPES_API_KEY` only for code generation) |

Every plugin defines a shared server **identically** (same name, command and version), so with several
plugins installed Claude Code starts it **once**. Servers launch with `npx`; each README has the
`cmd /c` wrapper for native Windows.

**Prefer one server you manage yourself?** Register it once at user scope and it serves every plugin and
project on your machine. Your org name then lives only in your own `~/.claude.json`. Keep these exact
names so the skills and agents recognise the tools:

```bash
claude mcp add --scope user ado -- npx -y @azure-devops/mcp@2.11.0 <your-org> --authentication interactive
```

```bash
claude mcp add --scope user playwright -- npx -y @playwright/mcp@0.0.86
```

```bash
claude mcp add --scope user figma -- npx -y mcp-remote@0.16.7 https://mcp.figma.com/mcp
```

```bash
claude mcp add --scope user mui-mcp -- npx -y @mui/mcp@0.1.10
```

What each connection shares with its provider is covered in [PRIVACY.md](PRIVACY.md).

### Your org's specifics stay on your machine

The plugins that need org facts (`bug-suite`, `ui-testing`, `api-testing`, `release-notes-suite`) ship none.
On first use they scan your tracker and codebase **read-only**, propose a workspace profile (project, boards,
populated work-item fields, the integration partners your product connects to, plans, brands, identity),
and save it to `.claude/workspace-profile.json` in **your** project only after you confirm. Keep that file
git-ignored. `qa-engineering` does the same with its own house-profile; `how-to-guides` with
`howto-brand.json`.

---

## After install — how it loads

- **Skills & commands** appear as `/<plugin>:<skill>` in a session. `claude plugin details <plugin>@shironigun`
  lists everything a plugin provides.
- **Agents** become available for Claude to delegate to; **hooks** run at their lifecycle events; **MCP
  servers** from an enabled plugin start automatically and show in `/mcp` (their tools are named
  `mcp__plugin_<plugin>_<server>__<tool>`). Toggle a server off in `/mcp` without uninstalling.
- Changes apply at **session start** or after **`/reload-plugins`** (MCP-server changes apply on the next
  session).
- **Where things live** (user scope, `~` = your home dir): enable state in `~/.claude/settings.json`; the
  marketplace clone in `~/.claude/plugins/marketplaces/shironigun/`; installed copies in
  `~/.claude/plugins/cache/shironigun/<plugin>/…`.
- **Updates** are not automatic for a third-party marketplace: run `claude plugin marketplace update shironigun`
  then `claude plugin update <plugin>@shironigun`, or enable auto-update in `/plugin` → Marketplaces →
  `shironigun`.

## Trust & safety

Plugins run with **your** privileges: their hooks, MCP servers and scripts. Install only plugins you trust.
Before installing, you can read a plugin's `.mcp.json`, `hooks/` and `scripts/` in this repo.
The plugins here keep **no secrets in the repo**: Azure DevOps signs in interactively (set `ADO_ORG` in the
shell that launches Claude Code), and framework credentials live in your
own git-ignored `.env`. See the [plugin security docs](https://code.claude.com/docs/en/plugins/security).

| Guarantee | How |
|---|---|
| Nothing is written to your tracker without you | Every create, publish and file step shows a preview and waits for your OK. |
| Research doesn't change anything | The documentation plugins read code, branches and tickets read-only: no commits, pushes or branch switches. |
| Your data stays yours | Product, tracker, brand and credentials live in your own git-ignored files, never in this repo. |
| Screenshots use demo data | `how-to-guides` takes shots from a local or test build and refuses any other host unless you allow it. |
| Films never run your app | `screenplay` rebuilds screens from the code with made-up data, never reads app data, and asks before its one download (playwright-core from npm, to check films). |
| Every change is checked | A validator scans every commit, push and pull request for leaks, secrets, unpinned servers and broken manifests; CI runs it with a read-only token. |

## How the marketplace is built

One repository, one catalog, eleven self-contained plugins. Claude Code reads the catalog when you add the
marketplace, installs the plugins you pick, and loads their components into your session.

<p align="center">
  <img src="assets/readme/architecture.svg" alt="How the marketplace is built: the catalog, plugins and components live in this repository; Claude Code installs them into your session; your org facts, credentials and tools stay on your machine, and writes wait for your OK" width="100%">
</p>

| Layer | What lives there | Who owns the facts |
|---|---|---|
| Catalog | `.claude-plugin/marketplace.json`: each plugin's name, category, description and folder | This repository |
| Plugin | `plugin.json`, icon, README, and the components below | This repository |
| Components | Skills (the method), agents, commands, hooks, MCP server definitions, helper scripts | This repository |
| Org facts | Tracker, boards, fields, brand, house profile | **You**, in git-ignored files in your own project |
| Credentials | Sign-in sessions and tokens | **You**, through each provider's interactive sign-in or your own `.env` |
| Your tools | Azure DevOps, Playwright, Figma and the MUI docs, reached through the MCP servers the plugins pin | **You**, with your own accounts |

## Engineering standards

Every rule below is checked by a tool, not left to review alone.

| Area | Standard | Enforced by |
|---|---|---|
| Manifests | kebab-case names, semver versions, a licence, a 512 to 2048 px icon, every reached host in `network.hosts` | `scripts/validate.py`, `claude plugin validate --profile directory` |
| Skills | Parseable frontmatter, name equals folder, third-person description up to 1024 characters, references only to skills in the same plugin | `scripts/validate.py` |
| MCP servers | `npx` launcher, exact version pins, org values only through `${ENV_VAR}`, one identical definition per server | `scripts/validate.py` |
| Leaks | No company information: no work email addresses, GUIDs, org URLs, custom field names, personal paths or secrets; a private denylist for real terms | `scripts/validate.py` on every commit, push and pull request |
| Contributors | Anyone, under their own name and a personal or GitHub address; never a work identity | `scripts/validate.py` |
| Tests | screenplay engine (221 `node:test` cases), standout scripts (7), feature-explainer content lint, design-intelligence compile check | [CI](.github/workflows/validate.yml) |
| Evaluations | `claude plugin eval` suites: qa-engineering (9 cases), screenplay (16 cases) | Run locally with `claude plugin eval` |
| Dependencies | Lockfiles committed; Dependabot version and security updates; CodeQL code scanning | GitHub |

<p align="center">
  <img src="assets/readme/quality-gates.svg" alt="Every change passes six gates: branch, pre-commit validator, pre-push validator, pull request, CI, and maintainer merge with a version bump" width="100%">
</p>

## Maturity and roadmap

Versions follow semver per plugin. **1.x** plugins have settled interfaces; **pre-1.0** plugins are in active
use but their skills, prompts and outputs may still change between minor versions.

| Plugin | Version | Stage | Planned (documented, not built yet) |
|---|---|---|---|
| [qa-engineering](plugins/qa-engineering/) | 0.9.3 | Pre-1.0 | Native support for trackers other than Azure DevOps |
| [qa-toolkit](plugins/qa-toolkit/) | 1.1.1 | 1.x | |
| [api-testing](plugins/api-testing/) | 1.1.3 | 1.x | |
| [ui-testing](plugins/ui-testing/) | 1.3.1 | 1.x | |
| [bug-suite](plugins/bug-suite/) | 0.4.0 | Pre-1.0 | |
| [release-notes-suite](plugins/release-notes-suite/) | 0.2.3 | Pre-1.0 | |
| [feature-explainer](plugins/feature-explainer/) | 0.2.2 | Pre-1.0 | |
| [how-to-guides](plugins/how-to-guides/) | 0.3.1 | Pre-1.0 | |
| [design-intelligence](plugins/design-intelligence/) | 0.2.5 | Pre-1.0 | A component library built from an existing codebase ([ROADMAP](plugins/design-intelligence/ROADMAP.md)) |
| [standout](plugins/standout/) | 0.2.0 | Pre-1.0 | |
| [screenplay](plugins/screenplay/) | 0.1.0 | Pre-1.0 | |

Known limits today: `qa-engineering` needs Claude Code 2.1.293 or later (its live status pane), and desktop
UI automation is out of scope.

## Contributors

| Contributor | GitHub | Contact | Plugins |
|---|---|---|---|
| Shironigun (maintainer) | [@shironigun](https://github.com/shironigun) | shironigun@gmail.com | All |
| Ayesha Imtiaz | [@aishaimt002](https://github.com/aishaimt002) | ayeshadis222@gmail.com | design-intelligence (co-author) |

## Contributing

Ideas, bug reports and fixes are welcome. Start with an issue: a
[bug report](https://github.com/shironigun/marketplace/issues/new?template=bug_report.yml) or a
[proposal](https://github.com/shironigun/marketplace/issues/new?template=proposal.yml), and agree the change
before writing code. [CONTRIBUTING.md](CONTRIBUTING.md) covers who can commit, branch and commit names, the
standards each plugin meets, and the checks to run; [CLAUDE.md](CLAUDE.md) is the full rulebook. Everyone
follows the [Code of Conduct](CODE_OF_CONDUCT.md).

## Security

Report vulnerabilities **privately** through
[GitHub's private reporting](https://github.com/shironigun/marketplace/security/advisories/new), never in a
public issue. [SECURITY.md](SECURITY.md) explains the scope and what happens next, and
[PRIVACY.md](PRIVACY.md) explains what each connection shares with its provider.

## Docs

- Per-plugin: `plugins/<plugin>/README.md`; the flagship also has [`plugins/qa-engineering/docs/`](plugins/qa-engineering/docs/).
- Repository: [CONTRIBUTING.md](CONTRIBUTING.md) · [SECURITY.md](SECURITY.md) · [PRIVACY.md](PRIVACY.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [CLAUDE.md](CLAUDE.md)
- Claude Code plugins: [overview](https://code.claude.com/docs/en/plugins/overview) ·
  [install](https://code.claude.com/docs/en/plugins/install) ·
  [CLI reference](https://code.claude.com/docs/en/plugins/cli-reference) ·
  [marketplaces](https://code.claude.com/docs/en/plugins/create-marketplace)

## License

[MIT](LICENSE) © 2026 shironigun and contributors. Third-party components keep their own licences; the README
icons are Material Icons (Apache-2.0).

## More from Mahmood

<table>
  <tr>
    <td width="33%"><a href="https://github.com/shironigun/Redline"><img src="https://raw.githubusercontent.com/shironigun/shironigun/main/assets/nav/redline.svg" alt="Redline: user story to reviewed tests and bugs" width="100%"></a></td>
    <td width="33%"><a href="https://shironigun.github.io/case-studies/ai-evaluation"><img src="https://raw.githubusercontent.com/shironigun/shironigun/main/assets/nav/evals.svg" alt="Skills Evals Lab: releasing AI features you can trust" width="100%"></a></td>
    <td width="33%"><a href="https://beacon-demo-2f8e.onrender.com"><img src="https://raw.githubusercontent.com/shironigun/shironigun/main/assets/nav/beacon.svg" alt="Beacon: board analytics that follow your filters" width="100%"></a></td>
  </tr>
  <tr>
    <td width="33%"><a href="https://shironigun.github.io"><img src="https://raw.githubusercontent.com/shironigun/shironigun/main/assets/nav/portfolio.svg" alt="Portfolio: case studies and the thinking behind them" width="100%"></a></td>
    <td width="33%"><a href="https://github.com/shironigun/PortSwigger-Learning"><img src="https://raw.githubusercontent.com/shironigun/shironigun/main/assets/nav/security.svg" alt="Web security labs: PortSwigger Academy lab write-ups" width="100%"></a></td>
    <td width="33%"></td>
  </tr>
</table>

---

<p align="center"><sub>Built and maintained by <a href="https://github.com/shironigun">shironigun</a> · Plugins for testing, releasing, explaining and showing software</sub></p>
