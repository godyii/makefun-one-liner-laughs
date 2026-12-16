from pathlib import Path

ENTRY = 'I told my alarm clock we needed space, so now it wakes me up from the kitchen — louder, and with judgment.'

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
