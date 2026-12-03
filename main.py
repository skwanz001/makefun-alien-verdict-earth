"""One-Star Earth: An Alien's Verdict.

Writes the entry text to /output/entry.txt.

The review is a disappointed alien tourist's one-star verdict on Earth:
the shuttle ride in as a cramped transport amenity, the locals'
applause on landing as the one specific grievance, and a deadpan
checkout verdict a real review site would publish. Two sentences,
245 characters, inside the gate's 1-250 character cap.
"""

import os

ENTRY = (
    "The shuttle was a metal tube where 200 strangers shared one bag of "
    "recycled air for nine hours, then applauded on landing as if not "
    "dying were a show. One star: checkout is compulsory, nobody will "
    "say when, and the front desk has never answered."
)


def main() -> None:
    # Gate check, same as the sealed scorer: UTF-8 text, 1-250 chars.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 250, f"entry is {len(text)} chars"
    assert text.count(".") + text.count("!") + text.count("?") <= 4
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
