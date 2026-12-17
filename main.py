import os

LINE = "I added is-odd to check 41,208 invoice IDs; its 14 dependencies now audit our checkout every Friday at 03:17."


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
