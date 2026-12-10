"""Write one short letter to a future self to /output/entry.txt.

The letter is fixed at build time so every run writes identical bytes:
no network, no clock, no randomness, standard library only.
"""

import os

LETTER = (
    "Dear future me, remember the night I kept 0.4 BTC on an exchange "
    "because moving it felt like paperwork. At 2:13 a.m. withdrawals "
    "froze, and by breakfast the balance was a screenshot, not money. "
    "I learned custody is not a setting; it is the whole lesson. Now I "
    "withdraw the same day I buy and test with a small amount first. "
    "Keep the keys where only your hands can reach them."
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
