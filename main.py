"""One dog, full evidence, still loyal to the pack leader."""

import os

JOKE = (
    "My dog has seen me dance, cry, and eat cereal for dinner, "
    "and still thinks I'm the pack leader."
)
assert len(JOKE) == 95 and len(JOKE) <= 200


def publish():
    """Drop the one-liner into /output/entry.txt for the judge."""
    directory = "/output"
    try:
        os.makedirs(directory, exist_ok=True)
        probe = os.path.join(directory, ".writable")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
    except OSError:
        directory = "output"
        os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE + "\n")
    return path


if __name__ == "__main__":
    # Loyalty, despite the cereal.
    print(publish(), len(JOKE), "chars, pack leader, somehow")
