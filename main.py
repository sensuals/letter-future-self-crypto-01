"""Write one short letter to a future self to /output/entry.txt.

The letter is fixed at build time so every run writes identical bytes:
no network, no clock, no randomness, standard library only.
"""

import os

LETTER = (
    "Dear future me,\n"
    "I put $2,800 of the fund in a memecoin a coworker called early. "
    "In a week it fell 55%: $1,540 gone, the lilies and photo hours "
    "5-8. We married with daisies; he left at four. I never told her "
    "why. I kept saying sorry for the daisies. A year later I told "
    "her. She went quiet. 'I wondered why you kept apologizing for "
    "the daisies.' Payday sends dated savings to a joint account she "
    "checks; no exchange app touches it. In that anniversary photo I "
    "look at her, not the camera.\n"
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
