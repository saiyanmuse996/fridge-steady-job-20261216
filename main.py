"""A one-liner about the hardest worker in the house."""
import os

LINE = "My fridge hums all night, so technically someone in this house has a steady job and it's not me."

def emit():
    folder = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder,"entry.txt"),"w",encoding="utf-8") as f:
        f.write(LINE+"\n")
    return folder

if __name__ == "__main__":
    print(len(LINE), "chars ->", emit())
