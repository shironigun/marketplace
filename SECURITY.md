# Security policy

Thank you for helping keep the shironigun marketplace and the people who use it safe.

## Reporting a vulnerability

**Please do not report security problems through public issues, pull requests or discussions.**

Report privately through GitHub's **[Report a vulnerability](https://github.com/shironigun/marketplace/security/advisories/new)**
form (the repository's *Security* tab → *Report a vulnerability*). Private vulnerability reporting is enabled on this
repository, so the report reaches the maintainer only.

### What to include

- A description of the issue and its impact: what an attacker could read, change or run.
- The affected component, file or version (commit SHA if you can).
- Steps to reproduce, a minimal proof of concept, or a failing test.
- Any conditions it depends on (configuration, provider, operating system).
- Whether you would like to be credited, and how.

Do not include real credentials, tokens or anyone's personal data in a report. If a proof of concept needs a
secret, describe it and use a placeholder.

## What happens next

| Step | Target |
|---|---|
| Acknowledge the report | within 5 working days |
| Confirm or decline, with reasoning | within 15 working days |
| Fix, or agree a mitigation and timeline | depends on severity; critical issues first |
| Publish a GitHub security advisory and credit the reporter (if wanted) | when a fix is available |

These are good-faith targets for a single-maintainer project, not a contractual service level.

## Please do not

- Open a public issue, pull request or discussion that describes an unfixed vulnerability.
- Access, modify or delete data that is not yours, or test against systems you do not own or have permission to test.
- Run denial-of-service, spam or social-engineering tests.
- Publish details before a fix or an agreed disclosure date.

## Scope

**In scope:** everything this repository ships to people who install it.

- Skills, agents, commands and hooks under `plugins/` (for example, a way to make a skill write to a tracker
  without the user's confirmation, read files it should not, or run code it should not).
- The MCP server definitions in each plugin's `.mcp.json` (pinning, launch arguments, environment handling).
- Scripts shipped inside plugins (`scripts/`, the screenplay `engine/`, the how-to-guides build) and the
  repository tooling (`scripts/validate.py`, `.githooks/`, `.github/workflows/`).
- The marketplace manifest (`.claude-plugin/marketplace.json`) and anything in the repository that leaks a
  secret or personal data.
- Prompt-injection paths that let untrusted content (a ticket, page, log or file a skill reads) bypass a
  human gate, exfiltrate data, or trigger a write.

**Out of scope here** (report to the owner of that software instead):

- Claude Code, the Claude apps, or the plugin system itself: [Anthropic's disclosure programme](https://www.anthropic.com/responsible-disclosure-policy).
- Third-party MCP servers the plugins launch (`@azure-devops/mcp`, `@playwright/mcp`, `mcp-remote`, `@mui/mcp`)
  and the services behind them (Azure DevOps, Figma, MUI): report to their maintainers.
- Findings that need an attacker to already control the user's machine, account or Claude Code settings.

## Supported versions

Plugins are versioned independently (see each `.claude-plugin/plugin.json`). Fixes land on `main` in a new
version of the affected plugin; earlier versions are not patched. Update with
`claude plugin marketplace update shironigun` and then `claude plugin update <plugin>@shironigun`.
