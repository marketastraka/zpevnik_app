NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
ALIASES = {
    "H": "B",
    "Db": "C#",
    "Eb": "D#",
    "Gb": "F#",
    "Ab": "G#",
    "Bb": "A#"
}

def normalize_note(note):
    if note in ALIASES:
        return ALIASES[note]
    else:
        return note

def transpose_note(note, semitones):
    """Transpose a musical note by a given number of semitones."""
    note = normalize_note(note)
    index = NOTES.index(note)
    new_index = (index + semitones) % len(NOTES)
    return NOTES[new_index]

print(transpose_note("C", 4))
print(transpose_note("H", 1))

print(transpose_note("H", 1))
print(transpose_note("Db", 2))