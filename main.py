import os

LINE = "I die at 11:47 because you've said 'one more episode' 312 nights running, and somebody in this house has to mean it."


def main():
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    out_dir = os.environ.get("ENTRY_OUT") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
