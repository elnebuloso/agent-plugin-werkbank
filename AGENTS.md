# Agent Guide

## Development

This section is the same in every `elnebuloso/agent-plugin-*` repo: change it in all of them or not
at all. What holds for one plugin only goes under "Plugin".

### Plugin description

- The one-sentence description lives in four places and must stay identical:
  `.claude-plugin/plugin.json`, the GitHub repo description, the plugin's entry in
  `elnebuloso/agent-plugins` (`.claude-plugin/marketplace.json` and its README table) and the first
  paragraph of `README.md`.
- When it changes, update all four — the marketplace repo and the GitHub description are separate
  steps; remind the user.

### Skills in README.md

- Each skill in `skills/` has its own section under `## Skills`, in the form of the existing ones. A
  skill and its section change in the same commit.
- Agents in `agents/` are building blocks of a skill and are described with it.

### Public repository

- Never commit tokens, credentials, internal hostnames or personal data.
- Third-party content only under an MIT-compatible license, with attribution. No license means no
  copying: the method may be credited, the text must be original.

### Git

- Conventional Commits in English, always with a scope: the skill, agent or rule, as in
  `fix(<skill-name>): …`, otherwise the area, such as `release`, `readme` or `agents`.
- One commit per completed, coherent step.
- Markdown prose wraps at 100 columns.
- Run `claude plugin validate .` before pushing. Ask before pushing.
- Never force-push, amend pushed commits, or hard-reset.

### Versioning

- Never change `version` in `.claude-plugin/plugin.json` by hand: a push to `main` releases from the
  commits since the last tag. Users get an update only through a new version.
- `fix:`, `perf:` and reverts → patch, `feat:` → minor, breaking changes → minor while pre-1.0 (the
  rule for that is in `.releaserc.json`). `docs`/`chore`/`ci`/`refactor`/`style` release nothing.
- The release commit lands on `main`: pull before the next push.

## Plugin

This repo is the `werkbank` plugin: skills and tools for daily software development.

### README.md

- A skill section is 2–4 lines of prose on purpose and core behaviour, no tables.
- The sections follow the order in which the skills are used.

### Settings from charter

A skill that needs a setting such as the ADR directory reads it from the rule the `charter` plugin
installed, `.claude/rules/agent-plugin-charter/<rule>.md`, and asks when that file is missing. It
never hardcodes the default.

### Language

`README.md` and the skill `write-documentation` are written in German; `AGENTS.md`, all other skills
and the agents in English.
