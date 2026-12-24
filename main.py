"""One text from an empty mug at 3 PM, for a make.fun bounty.

Three angles were drafted: a flat spreadsheet-cannot-refill-me text,
a cold-sip witness statement, and an afternoon-is-winning warning
ending on "per my last". The third won because it stacks a specific
workplace spiral with deadline pressure, so the mug sounds like the
only colleague telling the truth.
Revised after re-reading the brief: text-message voice, one line,
inside the 160-character gate.
"""
import os

ENTRY = (
    "this is your mug. the afternoon is winning. send coffee before "
    "you start answering emails with \"per my last\"."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 160
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
