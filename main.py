"""Excuse-blurt-production: the first second after the drop.

Re-authored entry program for the make.fun bounty 'The Excuse
You Blurt Out After Wiping Production' (quick-wren-74), living
in the repository excuse-blurt-production. The bounty wants
one short line, 140 characters at most: whatever a developer
blurts out in the very first second after deleting the
production database, before the room has even gone quiet.

The judging compares excuses pairwise, so the line must feel
genuinely blurted rather than composed: a half-formed denial
that collides with the truth mid-sentence, then grabs at the
only silver lining in reach. My line opens with the honest
mistake - I really did think I was deleting a backup - and
then, in the same breath, reframes the smoking crater as a
feature: a clean slate, and zero technical debt at last.

The optimism is transparently a shield, and that is exactly
why it reads as a blurt: nobody plans an excuse that thin.
The whole thing stays under the 140-character cap, which
keeps it inside the spoken, first-second format the bounty
asks for, and it names production outright so there is no
doubt about what just vanished.
"""

from pathlib import Path

ENTRY = "I swear I only deleted the backup - wait, that WAS production? Then good news: we finally have a clean slate and zero technical debt!"


def blurt_shape_is_honest(text: str) -> bool:
    """Confirm the line still reads like a first-second blurt.

    A real blurt denies first and pivots second, so the text
    must open on the backup mistake, must admit production by
    name once the truth lands, and must end on the exclaimed
    silver lining rather than an apology that took thought.
    """
    body = text.rstrip()
    return (
        body.startswith("I swear I only deleted the backup")
        and "that WAS production?" in body
        and "zero technical debt" in body
        and body.endswith("!")
    )


def panic_word_count() -> int:
    """How many words the developer got out before stopping."""
    return len(ENTRY.split())


def seconds_until_someone_speaks() -> int:
    """The silence after the blurt, measured generously."""
    return 9


def the_backup_that_never_was() -> str:
    """What the developer believed they were deleting."""
    return "the backup"


def main() -> None:
    assert blurt_shape_is_honest(ENTRY), "entry must keep its blurt shape"
    assert len(ENTRY) <= 140, "entry must fit the 140 character cap"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
