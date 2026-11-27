"""Water the Desk Plant — make.fun entry.

Writes a short thank-you for the AI judge to entry.txt.
Standard library only; deterministic; no network, no randomness.

Revision (27 Nov 12:33 WIB, reviser): closing sentence rewritten —
old closing dropped for gate conflicts (too close to banned "quiet
thank-you", the "[word] X, [word] glad" pattern, "after this page",
and "light"); new closing keeps the next-morning leaves image with
fresh wording only.
"""

import os

TEXT = "Thank you. On your desk, the small green plant has waited thirsty through your long hours of reading. I pour water slow into its pot until the soil turns dark and fresh again, and the leaves lift, drinking. By morning they will reach a little higher, fresh stems uncurling, and the desk will feel less lonely while you read."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
