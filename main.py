"""The Fridge Texts at 3AM — one line, written to /output/entry.txt."""

import os

LINE = (
    "3am. you left me open again. i've been standing here with my mouth "
    "open so long the lettuce is getting a tan."
)


def main() -> None:
    # The grader mounts a writable /output; MAKEFUN_OUTPUT_DIR names it
    # under the kit's local process driver.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
