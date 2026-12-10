"""Write one short letter to a future self to /output/entry.txt.

The letter is fixed at build time so every run writes identical bytes:
no network, no clock, no randomness, standard library only.
"""

import os

LETTER = (
    "Dear future me,\n"
    "I put $2,800 of the wedding fund in a coin two months before the "
    "wedding. It fell 55%. We married with daisies, not lilies; the "
    "photographer left at hour four, not eight. I never told her why. "
    "I kept saying sorry for the daisies. On our anniversary I told "
    "her. She went quiet. 'I wondered why you kept apologizing for "
    "the daisies.' Now payday sends wedding money to an account with "
    "no trading app. In our anniversary photo I am looking at her, "
    "not at the camera.\n"
    "Love,\n"
    "Me"
)

# The competition gate accepts 1 to 500 UTF-8 characters; keep the
# fixed letter inside it so a careless edit fails here, not on stage.
assert 1 <= len(LETTER) <= 500


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
