import os

LINE = "Your iceberg is tap water with ambition. This cube is single-origin glacier, hand-chipped, aged ten thousand years — the ice your neighbours only pretend they can afford."


OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
