import os

LINE = (
    "I didn't vanish; I escaped the taxi you left me dripping in — you only "
    "hold me when you're wet, forget me when you're dry, and my wind-bent "
    "rib finally filed for divorce."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
