import os

TEXT = "★☆☆☆☆ Died 47 times in the same spike pit, blamed lag every time, and still hasn't found the jump button I was literally born with."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)
    print(TEXT)


if __name__ == "__main__":
    main()
