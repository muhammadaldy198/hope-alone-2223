"""Write the valuation-disconnect call for the judge."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: Nvidia "
    "trades at eight times earnings that doubled; Bitcoin trades "
    "on hope alone."
)
OUTPUT = "/output/entry.txt"


def write_call():
    assert 1 <= len(CALL) <= 180
    # A multiple on one side, a mood on the other.
    out_dir = os.path.dirname(OUTPUT)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
