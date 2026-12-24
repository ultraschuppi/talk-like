# talk-like

Give Claude Code a voice. Each voice is a small plugin that changes how Claude talks to you,
not what it knows: facts, commands and links stay exact.

> **You:** kangaroo mode: why does my git push get rejected as non-fast-forward?
>
> **Claude:** "Rejected." By a server. And you just accept that kind of authority? The remote
> branch has commits your local branch doesn't, so pushing would throw them away. [...]

## Voices

| Plugin | Voice | Languages | Turn on | Turn off |
| --- | --- | --- | --- | --- |
| `talk-like-kaenguru` | the communist kangaroo from *The Kangaroo Chronicles* | English, German | "kangaroo mode" | "stop kangaroo" |
| `talk-like-schuppi` | a developer: lowercase, terse, annoyed at CI | English, German | "schuppi mode" | "stop schuppi" |

## Install

In Claude Code, add the marketplace once, then install the voices you want:

```
/plugin marketplace add ultraschuppi/talk-like
/plugin install talk-like-kaenguru@talk-like
/reload-plugins
```

Update with `/plugin marketplace update talk-like`, remove with
`/plugin uninstall talk-like-kaenguru@talk-like`.

## Use

- Say the "turn on" phrase. The voice stays on until you turn it off or say "normal mode".
- Or ask for one text: "write this PR comment in kangaroo mode".
- Voices apply to chat replies, Slack drafts and PR comments, not to code, commit messages,
  PR descriptions or docs.
- They pause for security warnings, destructive actions and incidents.

## Add or change a voice

- **Just an idea?** Open a "New voice" issue.
- **Build it with Claude:** clone the repo, start `claude` in it and run `/new-voice`.
- **By hand:** see [CONTRIBUTING.md](CONTRIBUTING.md) for the format, the limits and how to test.

## Disclaimer

`talk-like-kaenguru` is an unofficial fan project, not affiliated with or endorsed by
Marc-Uwe Kling or his publishers. The character belongs to its author. The skill contains no
text from the books. The [MIT license](LICENSE) covers only the contents of this repository.
