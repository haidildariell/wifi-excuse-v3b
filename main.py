import os

OPENING = "Sorry, I serve forty-one devices, and the robot vacuum just rezoned the hallway,"
CLOSING = "leaving me holding a tiny detour sign."
ENTRY = OPENING + " " + CLOSING


def render_entry():
    return OPENING + " " + CLOSING


def validate_entry(text):
    if not text or "\n" in text:
        raise ValueError("entry must be a single non-empty line")
    if text != ENTRY:
        raise ValueError("entry drifted from the chosen line")
    return text


def write_entry():
    text = validate_entry(render_entry())
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return path


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
