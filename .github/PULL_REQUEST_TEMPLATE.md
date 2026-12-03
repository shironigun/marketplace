<!-- Title: conventional commit, e.g. fix(release-notes-suite): quote the harvester description -->

## What changed

<!-- What and why, in a few lines. Link the issue: Closes #N -->

## Behaviour change

<!-- Does any skill now produce different output, ask different questions, or reach a new host? Say so, or write "None". -->

## Verification

- [ ] `python3 scripts/validate.py` reports **0 errors**
- [ ] The touched plugin's own checks pass (tests, content lint, `py_compile`; see CONTRIBUTING.md)
- [ ] `claude plugin validate plugins/<name>` and `--profile directory` pass for every touched plugin
- [ ] The plugin `version` is bumped in `.claude-plugin/plugin.json`
- [ ] The plugin README, `marketplace.json` description and README card are updated where needed

## Safety

- [ ] No real company, product, customer, colleague, ticket, URL, token or personal data
- [ ] Tracker or repository writes stay behind a user approval
- [ ] New dependencies are pinned, and every new network host is listed in `network.hosts`
