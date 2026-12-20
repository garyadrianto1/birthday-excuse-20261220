import os

ENTRY = "I remembered at 11:58 p.m., drafted a text so good it scared me, and deleted it out of respect for our friendship."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Harden output: tolerate an unwritable preferred directory.
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    try:
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"):
            pass
    except OSError:
        out_dir = "."
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
