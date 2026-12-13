# Anki shadowing template

A free Anki note type for **shadowing**: hear a sentence, say it with the speaker, then check. Two cards per sentence:

1. **Listen and shadow**: you only hear the sentence. Say it out loud with the speaker, then flip to see the text and the translation.
2. **Read and say**: you see the sentence. Say it first, then flip to hear how a native speaker says it.

Works on Anki desktop, AnkiMobile (iPhone) and AnkiDroid, in light and dark mode. If a card has no audio file, Anki reads the sentence with its built-in voice.

![The two cards, front and back, in light and dark mode](preview-cards.png)

## Try it

Download [`ShadowSub-Shadowing-Spanish.apkg`](ShadowSub-Shadowing-Spanish.apkg) and open it with Anki. It has 5 everyday Spanish sentences (10 cards) and adds the note type **ShadowSub Shadowing**.

## Use it for your own sentences

Fields: `Sentence`, `Translation`, `Audio` (a `[sound:...]` clip), `Reading` (furigana, pinyin, stress marks), `Notes`, `Source`.

- **Other languages**: in *Tools → Manage Note Types → ShadowSub Shadowing → Cards*, replace `es_ES` with your language code (`fr_FR`, `de_DE`, `ja_JP`, `ko_KR`, `pt_PT`, `en_US`...). This only matters for cards without an audio file.
- **Your own audio**: put the clip in `Audio`. Real speakers beat the built-in voice every time.
- **Build the sample deck yourself**: `pip install genanki && python build_deck.py`. The card HTML and CSS are in [`note-type/`](note-type).

## Sentences with the speaker's own audio

[ShadowSub](https://shadowsub.com) turns any YouTube video, podcast or your own file into shadowing and dictation practice, and exports the sentences you keep to Anki with the line they came from. Free in the browser, no sign-up.

## License

MIT. Use, change and share freely.
