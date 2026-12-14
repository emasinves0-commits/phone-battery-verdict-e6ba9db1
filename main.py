"""Write the one-line battery verdict to the output directory."""

import os

LINE = (
    "At 3%, my verdict: you used my flashlight to find the charger, "
    "then filmed the sunset you drove two hours to watch."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
