# Agent Guide

## Language

- `README.md`, skills (`SKILL.md`) and agents are written in German.
- `AGENTS.md` and commit messages are written in English.

## Plugin description

- The one-sentence description lives in four places and must stay identical:
  `.claude-plugin/plugin.json`, the GitHub repo description, the plugin's entry in
  `elnebuloso/agent-plugins` (`.claude-plugin/marketplace.json`) and the first
  paragraph of `README.md`.
- When it changes, update all four (the marketplace repo and the GitHub description
  are separate steps — remind the user).

## Skill documentation in README.md

- Every skill in `skills/` is documented in the `## Skills` section of `README.md`.
- Each skill gets its own subsection, no tables:
  - Heading: ``### <Name> – `/<plugin-name>:<skill-name>` `` — skills are invoked
    prefixed with the plugin name from `.claude-plugin/plugin.json`.
  - Below it: a short prose description (2–4 lines) covering purpose and the
    core behavior.
- Order the subsections to match the natural workflow the skills are used in.
- Agents in `agents/` are internal building blocks of skills and get no README
  section of their own; describe them as part of the skill that uses them.
- Whenever a skill is added, renamed, removed, or its behavior changes, update
  its README.md section in the same work step — skill and documentation are
  committed together and must never drift apart.

## Public repository

- This repo is public. Never commit tokens, credentials, internal hostnames or
  personal data.
- Third-party content (skills, prompts, text) only under an MIT-compatible license,
  with attribution. No license means no copying — write it yourself; the method
  may be credited, the text must be original.

## Git

- Conventional Commits, English. Example: `fix(auth): handle expired tokens on refresh`
- Stage and commit changes independently after each completed, coherent work step.
- Run `claude plugin validate .` before pushing.
- Ask before pushing.
- Never force-push, amend pushed commits, or hard-reset.

## Versioning

- The plugin version lives in `.claude-plugin/plugin.json`. Claude Code detects
  updates by this version only — without a bump, users get no update.
- Never change the version by hand. On a push to `main`, `.github/workflows/release.yml`
  runs semantic-release, which derives it from the Conventional Commits since the last
  tag, commits it as `chore: release <version>`, tags `v<version>` and publishes the
  GitHub release.
- `fix:`, `perf:` and reverts → patch, `feat:` → minor. While pre-1.0, a breaking change
  (`feat!:` / `BREAKING CHANGE:`) bumps the minor too; the rule in `.releaserc.json` that
  does this goes when 1.0 is due. `docs`/`chore`/`ci`/`refactor`/`style` release nothing.
- The release commit lands on `main`: pull before the next push.

<!-- BACKLOG.MD GUIDELINES START -->
<!-- backlog.md-instructions-version: 2.0.0 -->
<h2>Backlog.md</h2>
<p>This project uses Backlog.md for tasks (plans, acceptance criteria, Q&amp;A), drafts, milestones, docs and project decisions.</p>
<ul>
<li><code>backlog agent-instructions</code> — Start here for Backlog work.</li>
<li><code>backlog &lt;command&gt; --help</code> — Commands and options (record changes via CLI only).</li>
</ul>
<!-- BACKLOG.MD GUIDELINES END -->
