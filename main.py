"""One household, one steady job, and the punchline comes last."""

import os

JOKE = (
    "Someone in this house has a steady job, works nights, "
    "and hums — the fridge."
)
assert len(JOKE) == 76 and len(JOKE) <= 200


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
    # Night shift, humming on.
    print(publish(), len(JOKE), "chars, steady job, somehow")
