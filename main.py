from pathlib import Path

ENTRY = (
    "I resign, effective today: I have held your ornaments, drunk from a bowl "
    "of tap water, and shed needles into every sock you own. Please drag me "
    "to the curb gently\u2014I was briefly the brightest thing in the room, "
    "and I would like to leave that way."
)

if __name__ == "__main__":
    for out in (Path("/output/entry.txt"), Path(__file__).parent / "output" / "entry.txt"):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(ENTRY, encoding="utf-8")
        except OSError:
            pass
    print(ENTRY)
