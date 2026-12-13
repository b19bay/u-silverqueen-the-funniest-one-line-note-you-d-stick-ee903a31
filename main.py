import os

LINE = "Your glasses are on the sink, cleaned, folded arms and all — third morning running. I charge one kiss per rescue, payable tonight."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
