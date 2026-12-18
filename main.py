"""Cat's Out-of-Office variant entry.

Writes one deadpan auto-reply line to /output/entry.txt: the cat has
taken charge while its owner is on vacation and treats incoming mail
the way cats treat anything left near the edge of a desk.
"""

import os

ENTRY = (
    "Out of office: my owner is on vacation, so I'm in charge. "
    "Your email has been received, reviewed, and knocked off the desk "
    "for reasons I refuse to explain."
)


def write_entry(path="/output/entry.txt"):
    """Write the entry line as UTF-8, creating the output dir if needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return path


def main():
    # Gate self-check: 1 to 200 characters, not only white space.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    write_entry()


if __name__ == "__main__":
    main()
