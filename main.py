from pathlib import Path

LINE = "Restart required: I waited until you had 40 unsaved tabs, a half-written email, and exactly 4% battery — update now, or I'll ask again during your presentation."

def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)

if __name__ == "__main__":
    main()
