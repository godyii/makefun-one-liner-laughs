from pathlib import Path

ENTRY = "My houseplant and I have an agreement: I water it, and it pretends my singing is rain."

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
