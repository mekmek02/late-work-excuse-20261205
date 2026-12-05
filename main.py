"""Write the late-for-work excuse to /output/entry.txt.

One tight line said straight-faced at the office door: a Roomba holds
its owner hostage in the kitchen and is bought off with a promotion.
No traffic, alarm clock or flat tyre. Offline and deterministic.
"""

import os

ENTRY = (
    "Sorry I'm late: my Roomba held me hostage in the kitchen "
    "until I promoted it to head of security."
)


def output_path() -> str:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        os.makedirs(configured, exist_ok=True)
        return os.path.join(configured, "entry.txt")
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return "/output/entry.txt"
    except OSError:
        pass
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
