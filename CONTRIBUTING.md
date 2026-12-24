# Contributing

New voices are welcome: characters, types, dialects, yourself. A voice can speak any language,
one is enough. Everything around it is in English: issues, pull requests, docs and the
instructions in `SKILL.md`. Only the examples and trigger phrases are in the voice's language.

## Add a voice

**With Claude:** fork and clone the repo, start `claude` in it, run `/new-voice`. It asks a few
questions, builds the plugin and tests it.

**By hand** (needs Python 3, nothing to install):

1. `python3 scripts/new_voice.py pirate "Talks like a pirate who has seen too many deployments."`
2. Replace every TODO in the new `SKILL.md`.
3. Add a row to the table in `README.md`.
4. `python3 scripts/check.py`
5. Try it: `claude --plugin-dir plugins/talk-like-pirate`, then say "pirate mode".
6. Open a pull request with one sample reply.

**No time?** Open a "New voice" issue, somebody else can build it.

## Change a voice

Edit its `SKILL.md`, raise `version` in its `plugin.json` (otherwise users do not get the
update), then do steps 4 to 6.

## Where things are

| Path | What it is |
| --- | --- |
| `plugins/talk-like-<name>/skills/talk-like-<name>/SKILL.md` | the voice itself |
| `plugins/talk-like-<name>/.claude-plugin/plugin.json` | name, version, description |
| `.claude-plugin/marketplace.json` | list of all voices |
| `template/SKILL.md` | starting point for new voices |
| `scripts/` | `new_voice.py` creates a voice, `check.py` checks the format (also in CI) |
| `.claude/skills/new-voice/` | the `/new-voice` command |

## The format

Every voice has these five sections. The rest is yours: order, humour, extra sections.

| Section | What has to be in it |
| --- | --- |
| `## Scope` | where it applies, and `"stop <name>"` to turn it off. No code, commits, PR descriptions or docs |
| `## Language` | which languages, and when it switches |
| `## Rules` | how it sounds. Facts, commands and links stay exact |
| `## Examples` | at least five, written by you |
| `## Drop the voice` | plain language for security warnings, destructive actions, incidents and people in trouble |

The description in the header names the trigger, like `"pirate mode"`. If two voices are on, the
last one switched on wins. Each plugin is installed on its own, so its `SKILL.md` must contain all
its rules and cannot link to files outside the plugin.

## Limits

- **Real private people** only with their consent. Best case, they submit themselves.
- **Public figures** only as an obvious parody of style, with no invented statements that could
  pass as real.
- **No private messages and no internal names**, not even your own company's.
- **No quotes** from books, films, shows or songs. Imitate the attitude, write new lines.
- **No voices that mock people** for origin, disability, religion, gender or similar.

Taste is not a reason to reject a voice. If it keeps the format and the limits, it goes in.

By contributing you agree that your contribution is under the [MIT license](LICENSE).
