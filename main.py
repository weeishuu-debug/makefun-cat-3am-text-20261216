from pathlib import Path

ENTRY = '3:07 AM — "wake up. the bowl is at 40%. this is not a drill."'


def main():
    out = Path(__file__).parent / "output"
    out.mkdir(exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
