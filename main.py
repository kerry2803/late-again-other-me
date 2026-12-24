import os

ENTRY = "My building's automatic door counted me as two people at 8:12 and kept reopening for the other me; guard Tomas is still checking the lobby cameras for him."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n"
    assert len(ENTRY) <= 160
    assert ENTRY.count("\n") == 0


if __name__ == "__main__":
    main()
