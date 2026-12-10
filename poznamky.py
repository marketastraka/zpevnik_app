NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
NOTES[0]
NOTES.index("E")

# Integer division example
7//2

# remainder example
7 % 2
14 % 12

# combined example
7 // 2, 7 % 2

def double(x):
    return x * 2

result = double(5)
print(result)

REGIONS = {
    "C": "Central",
    "D": "Delta",
    "E": "Eastern",
    "F": "Far West",
    "G": "Gulf",
    "A": "Atlantic",
    "B": "Bay"
}

"C" in REGIONS
"Z" in REGIONS

REGIONS["C"]