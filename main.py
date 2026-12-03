import os

GIVEN = "I gave you 99% of my life"
KEPT = "this last percent I'm keeping for the drama"
LINE = GIVEN + "; " + KEPT + "."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
