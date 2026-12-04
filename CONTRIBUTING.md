# Contributing

Thank you for wanting to improve the shironigun marketplace. This repository is public and every plugin in it
runs inside other people's Claude Code sessions, so contributions go through a few deliberate gates. This page
explains them; [`CLAUDE.md`](CLAUDE.md) is the full rulebook that people and agents both follow.

## Ways to contribute

| You want to | Do this |
|---|---|
| Report a bug in a plugin | Open a [bug report](https://github.com/shironigun/marketplace/issues/new?template=bug_report.yml). |
| Suggest a plugin, skill or improvement | Open a [proposal](https://github.com/shironigun/marketplace/issues/new?template=proposal.yml) and wait for a maintainer reply before writing code. |
| Fix documentation | Open a proposal or a pull request from an approved branch (see *Who can commit*). |
| Report a vulnerability | **Do not open an issue.** Follow [`SECURITY.md`](SECURITY.md). |

Please follow the [Code of Conduct](CODE_OF_CONDUCT.md) in issues, pull requests and reviews.

## Who can commit

Commits come from the maintainer, **shironigun**, and from **named collaborators** listed in
[`CLAUDE.md`](CLAUDE.md) (rule 3) and in `scripts/validate.py`. The validator rejects commits from anyone else,
by design: it is how this repository keeps author identities and published contact details under control.

To contribute code, open a proposal first. If the maintainer agrees, they add you as a named collaborator for
the plugins you will work on. Your commits must then use your **GitHub noreply email**, never a work or
personal address.

## Set up a clone

```bash
git clone https://github.com/shironigun/marketplace.git
cd marketplace
git config core.hooksPath .githooks            # runs the validator on commit and push
git config user.name  "<your GitHub name>"     # as listed in CLAUDE.md
git config user.email "<id>+<login>@users.noreply.github.com"
python3 -m pip install pyyaml                  # the validator needs PyYAML
```

Optionally create `.leak-denylist.local` at the repository root (git-ignored): one regular expression per line
for private terms that must never be committed. The validator scans every tracked text file against it.

## Branches, commits and pull requests

- **One branch per piece of work**, cut from `main`: `<type>/<scope>-<short-topic>`, lowercase, at most about
  50 characters. `type` is one of `feat`, `fix`, `docs`, `refactor`, `chore`, `test`, `ci`, `security`;
  `scope` is the plugin folder, or `repo` / `assets` / `docs` for marketplace-wide work.
  Example: `fix/release-notes-suite-yaml-frontmatter`.
- **Commits** follow conventional commits with the same scope: `fix(release-notes-suite): quote the harvester description`.
  No `Co-authored-by` or `Signed-off-by` trailers, model names, tool attribution or session links.
- **Never commit to `main`.** Changes land through a pull request. The PR title mirrors the main commit; the
  body says what changed, any behaviour change, and how you verified it, and links the issue (`Closes #N`).
- **Bump the plugin's `version`** (semver) in `.claude-plugin/plugin.json` in the same pull request.

## Standards every plugin meets

- **Product-neutral.** A plugin ships the method; each user's organisation supplies the facts at run time from a
  git-ignored local profile (`.claude/workspace-profile.json` and its documented schema). Never hard-code a
  value the profile can supply, and never publish employer, product, customer, colleague or tracker details.
  Examples use the shared fictional placeholders (`Product`, `PARTNER-A`, `Contoso Outdoor [10001]`, `#1001`,
  `example.com`) and say they are illustrative.
- **Human-gated writes.** Discovery and research are read-only. Any tracker or repository write is shown as a
  draft and happens only after the user approves it.
- **Skills** (`skills/<name>/SKILL.md`): YAML frontmatter with `name` equal to the folder name and a
  third-person `description` (at most 1024 characters, no `<` or `>`) that says what the skill does and when to
  use it. Body under about 500 lines; detail goes in `references/`. A skill names only skills in its own plugin.
- **Agents** declare `name`, `description` and an explicit `tools` list; **commands** declare `description`.
- **Manifests**: kebab-case `name`, semver `version`, `description`, `author` (`{ "name": "shironigun" }`),
  domain-neutral `keywords`, a `license`, a 512 to 2048 px square `.claude-plugin/icon.png`, `network.hosts`
  for every host the plugin reaches, and `privacyPolicyUrl` (pointing at [`PRIVACY.md`](PRIVACY.md)) for any
  remote MCP server.
- **MCP servers** (`.mcp.json`): only the `mcpServers` key, the `npx` launcher, an exact version pin, and
  organisation values only through `${ENV_VAR}` expansion. A server used by several plugins has one identical
  definition everywhere.
- **Hooks and scripts** run only what the plugin needs, never fetch and execute remote code, and never send
  user data to a third party.

## Checks before you open a pull request

| Check | Command |
|---|---|
| Marketplace validator: **0 errors** | `python3 scripts/validate.py` |
| Claude Code's plugin validator | `claude plugin validate plugins/<name>` and `claude plugin validate plugins/<name> --profile directory` |
| screenplay engine tests | `node --test plugins/screenplay/engine/test/*.test.js` |
| standout script tests | `node --test plugins/standout/skills/revamp/scripts/test/scripts.test.mjs` |
| feature-explainer content lint | `node plugins/feature-explainer/skills/feature-explainer/scripts/lint-content.test.js` |
| design-intelligence capability scripts | `python3 -m py_compile plugins/design-intelligence/capabilities/*/*.py` |

The same validator and tests run in CI on every pull request ([`.github/workflows/validate.yml`](.github/workflows/validate.yml)).

## Documentation that must change with the code

- The plugin's own `README.md`.
- Its entry in [`.claude-plugin/marketplace.json`](.claude-plugin/marketplace.json), with a description that
  matches the README.
- For a new plugin or a changed card, the artwork table in
  [`assets/readme/generate.mjs`](assets/readme/generate.mjs) (`PLUGINS`, `USECASES`, its diagram and map lane),
  then `node assets/readme/generate.mjs`, and the catalog in the root [`README.md`](README.md).

## Review and approval

The maintainer reviews every pull request. A pull request is merged only when CI passes, the review is approved
and the audit in the PR body is complete. The maintainer may ask for changes, split work into smaller pull
requests, or decline a contribution that does not fit the marketplace.

## Dependencies and third-party code

- Pin exact versions for MCP servers and commit lockfiles for any `package.json` you add.
- Do not copy code, prompts, icons, fonts or images from elsewhere unless their licence allows it, and say where
  they came from in the pull request. Third-party material keeps its own licence and notices.
- Prefer no dependency over a new one; explain any you add.

## Intellectual property and licensing

- Only submit work you wrote yourself or have the right to submit. Do not submit anything that belongs to your
  employer or a client, or that you received under confidentiality.
- Contributions are accepted under the repository's licence, as stated in [`LICENSE`](LICENSE) at the time of
  the contribution.
- A merged contribution does not make you a maintainer and gives you no rights to the shironigun name, the
  marketplace's identity or its artwork.
- For substantial contributions the maintainer may ask you to agree to written contribution terms before
  merging. Nothing is merged until the maintainer has approved it.
