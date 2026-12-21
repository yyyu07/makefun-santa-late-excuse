"""Santa's Late Delivery Excuse.

Prints one line: Santa, standing at your door holding a package
nobody expected, explaining why the present is late.
"""

import os

LINE = (
    "Sorry I'm late — your cat ordered a forty-pound bag of catnip "
    "on your account, and the eight raccoons who intercepted my sleigh "
    "are still outside demanding shared custody — one of them is "
    "wearing my hat."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "line.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
