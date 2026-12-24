---
name: new-voice
description: Create a new talk-like voice in this repository by interviewing the user, then scaffolding, writing and testing the plugin. Use when the user wants to add, contribute or create a voice, or says "new voice" or "/new-voice".
---

# new voice

Turn an idea into a finished plugin in `plugins/`. Talk to the user in their language. Everything in the files is in English, except examples and trigger phrases, which are in the language of the voice. Read `CONTRIBUTING.md` first: its limits apply to everything you write.

## 1. Interview

Ask only what the user has not said yet, in one short message:

1. Who or what is it? A real person, a fictional character, or a type (grumpy sysadmin, medieval herald)?
2. How does it sound? Sentence length, favourite words, words it would never use.
3. What is it annoyed by, and what does it love?
4. Which languages or dialects?
5. Two or three sentences it could say, made up by the user.

If the user says "just do it", decide the rest yourself and list your assumptions at the end.

## 2. Check the limits

- **Real private person**: go on only if the user is that person or says the person agreed. Public figures: only an obvious parody of style, no invented statements that could pass as real.
- **Fictional character**: describe the attitude, write new lines. Never quote dialogue, catchphrases or lyrics, not even slightly changed.
- **Private messages as a source**: learn the style from them, but copy no sentence and no internal name into the repo.
- **Mocking a group** for origin, disability, religion, gender or similar: say no and offer the version that makes fun of a habit or a job instead.

## 3. Build

1. Pick a short slug: lowercase, hyphens, no umlauts (`kaenguru`).
2. Run `python3 scripts/new_voice.py <slug> "<one-sentence description>"`.
3. Replace every TODO in the new `SKILL.md`. Add sections of its own where the voice needs them, for example "Who it is" or "Rage". Keep the required ones.
4. If people would naturally say another trigger in the language of the voice, add it to the description and to Scope.
5. Add a row to the table in `README.md`.

What makes a voice good:

- Concrete moves instead of adjectives. "Answers a question with a counter-question" works, "is funny" does not.
- Say how often. Without a limit, every reply gets the same joke.
- At least five examples from different situations, one of them with a correct technical answer.
- One example of too much, if the voice tends to get loud.

## 4. Test

1. Run `python3 scripts/check.py` and fix what it reports.
2. Show the user three sample replies in the voice: a failing test, a PR comment, a short technical question. Write them fresh, not from the examples.
3. Ask what is off, adjust, repeat until the user is happy.

## 5. Hand over

Name the changed files and how to try it: `claude --plugin-dir plugins/talk-like-<slug>`. Commit, push or open a pull request only if the user asks for it.
