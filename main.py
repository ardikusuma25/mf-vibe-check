# Vibe Check
# One funny, specific line (1-199 chars) naming the vibe our own codebase gives off.
# Judge criteria in order: on-vibe, specificity, humour, truth, freshness.

import os

ENTRY = 'My codebase gives off witness-protection energy: every program that fails gets a new repo, a new name ending in -2, and strict instructions never to speak of the first one.'


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
