"""Build the sample deck ShadowSub-Shadowing-Spanish.apkg from the note type in note-type/.

pip install genanki && python build_deck.py
The sample cards have no audio files: Anki reads them with its built-in voice (tts).
Cards you make in ShadowSub (shadowsub.com) carry the speaker's own audio clip instead.
"""
from pathlib import Path
import genanki

HERE = Path(__file__).parent
T = lambda name: (HERE / "note-type" / name).read_text(encoding="utf-8")

MODEL = genanki.Model(
    1765880000,  # fixed id: re-importing updates the same note type
    "ShadowSub Shadowing",
    fields=[{"name": n} for n in ["Sentence", "Translation", "Audio", "Reading", "Notes", "Source"]],
    templates=[
        {"name": "1 Listen and shadow", "qfmt": T("listen-front.html"), "afmt": T("listen-back.html")},
        {"name": "2 Read and say", "qfmt": T("read-front.html"), "afmt": T("read-back.html")},
    ],
    css=T("style.css"),
)

SOURCE = '<a href="https://shadowsub.com/shadowing/spanish">ShadowSub · Spanish shadowing</a>'
PHRASES = [
    ("¿Qué te pongo?", "What can I get you? (bar, shop)", "Heard in every bar in Spain."),
    ("Es que no me da la vida.", "I just don't have enough time for everything.", "Everyday Spain, said with a sigh."),
    ("¿Me pones un café con leche, por favor?", "Can I have a white coffee, please?", ""),
    ("Vale, nos vemos luego.", "OK, see you later.", ""),
    ("No pasa nada.", "No problem. / It's fine.", ""),
]

deck = genanki.Deck(1765880001, "ShadowSub · Shadowing (Spanish sample)")
for es, en, note in PHRASES:
    deck.add_note(genanki.Note(model=MODEL, fields=[es, en, "", "", note, SOURCE]))

genanki.Package(deck).write_to_file(HERE / "ShadowSub-Shadowing-Spanish.apkg")
print("wrote", HERE / "ShadowSub-Shadowing-Spanish.apkg", len(PHRASES), "notes,", len(PHRASES) * 2, "cards")
