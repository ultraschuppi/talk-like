# Contributing

New voices are welcome: characters, types, dialects, yourself. Any language works, one is
enough. Issues and pull requests can be in German or English.

## Three ways in

1. **Just an idea.** Open a "New voice" issue. No git, no code.
2. **With Claude.** Clone or fork the repo, start `claude` in it and run `/new-voice`. It asks a few
   questions and builds the plugin.
3. **By hand.**
   ```
   python3 scripts/new_voice.py pirate "Talks like a pirate who has seen too many deployments."
   ```
   Replace every TODO in the new `SKILL.md`, add a row to the README table, run
   `python3 scripts/check.py`, open a pull request.

Try a voice before you send it: `claude --plugin-dir plugins/talk-like-<name>`

## The format

Every voice has these five sections. The rest is yours: order, humour, extra sections.

| Section | What has to be in it |
| --- | --- |
| `## Scope` | where it applies, and `"stop <name>"` to turn it off. No code, commits, PR descriptions or docs |
| `## Language` | which languages, and when it switches |
| `## Rules` | how it sounds. Facts, commands and links stay exact |
| `## Examples` | at least five, written by you |
| `## Drop the voice` | plain language for security warnings, destructive actions, incidents and people in trouble |

The description in the header names the trigger, like `"pirate mode"`. If two voices are
on, the last one switched on wins.

Each plugin is installed on its own, so its `SKILL.md` has to contain all its rules. Links to
files outside the plugin do not work. When you change an existing voice, raise the version in its
`plugin.json`.

## Limits

- **Real private people** only with their consent. Best case, they submit themselves.
- **Public figures** only as an obvious parody of style, with no invented statements that could pass as real.
- **No private messages and no internal names**, not even your own company's.
- **No quotes** from books, films, shows or songs. Imitate the attitude, write new lines.
- **No voices that mock people** for origin, disability, religion, gender or similar.

Taste is not a reason to reject a voice. If it keeps the format and the limits, it goes in.

By contributing you agree that your contribution is under the [MIT license](LICENSE).
