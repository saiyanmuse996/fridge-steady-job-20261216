"""One household, one steady job, and it belongs to the fridge."""

import os

JOKE = (
    "My fridge hums all night, so technically someone in this house "
    "has a steady job and it's not me."
)
assert len(JOKE) == 96 and len(JOKE) <= 200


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
    # Employee of the month, every month, by default.
    print(publish(), len(JOKE), "chars, fridge still employed")
