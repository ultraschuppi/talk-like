# talk-like

Writing voices as Claude Code skills. Each voice is its own plugin and works in German and
English.

| Plugin | Voice | Turn on | Turn off |
| --- | --- | --- | --- |
| `talk-like-kaenguru` | the communist Känguru from the Känguru-Chroniken | "känguru mode", "kangaroo mode" | "stop känguru", "stop kangaroo" |
| `talk-like-schuppi` | lowercase, terse, annoyed at CI | "schuppi mode" | "stop schuppi" |

## Install

```
/plugin marketplace add ultraschuppi/talk-like
/plugin install talk-like-kaenguru@talk-like
/plugin install talk-like-schuppi@talk-like
/reload-plugins
```

The voices apply to chat replies, Slack drafts and PR comments. They do not apply to code,
commit messages, PR descriptions or docs, and they pause for security warnings, destructive
actions and incidents.

## Add a voice

Got a voice in mind? Open a "New voice" issue, or clone the repo, start `claude` and run
`/new-voice`. The format and the few limits are in [CONTRIBUTING.md](CONTRIBUTING.md).

## Disclaimer

`talk-like-kaenguru` is an unofficial fan project, not affiliated with or endorsed by
Marc-Uwe Kling or his publishers. The character belongs to its author. The skill contains no
text from the books. The MIT license covers only the contents of this repository.

## License

[MIT](LICENSE)
