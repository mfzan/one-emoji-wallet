"""One emoji for your wallet today.

The whole entry is a single emoji: the melting face. It is the face
of a portfolio that is not crashing in one dramatic plunge but slowly
losing its shape, dripping away while its owner watches — the most
honest single glyph for a wallet on a bad day. A skull says dead, a
chart says numbers; a melting face says the value itself is coming
undone, and it does it with a joke instead of a eulogy.

The program writes exactly that one emoji, and nothing else, to
``entry.txt`` inside the grader's output directory: four bytes, no
newline, no space, no second character.
"""

import os

# The entry: U+1FAE0 MELTING FACE.
# Picked because it is a mood, not a symbol: every trader has felt
# their stack soften and slide away, and the face lands as a joke
# precisely because the pain behind it is real. A skull says dead and
# done; a melting face says the value is still coming undone right
# now, in front of you. It needs no caption and no explanation —
# anyone who has watched a wallet melt reads it in one glance.
EMOJI = "\U0001fae0"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(EMOJI)
    # The grader collects the output as another user, so the file
    # itself must be world-readable. Only the file is chmodded --
    # never the output directory, which the grader provides.
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
