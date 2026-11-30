"""The Funniest Gym Excuse.

Writes one line to /output/entry.txt: the funniest excuse for skipping
the gym today. Deterministic, stdlib only, no network, no randomness --
the same bytes on every run.

The line is the duel-tournament winner (see the duels notes): a squeaky
shoe that turns its owner into a toddler's squeaky toy. It beat the
treadmill-emergency-cord line in the final by a hair, on the fresher
surprise of the payoff. The excuse is stated up front ("I'm skipping the
gym today"), the laugh is one specific vivid detail, and the payoff lands
on the last few words.
"""

LINE = (
    "I'm skipping the gym today because my shoes squeak on every step, "
    "and last time a toddler followed me around for ten minutes thinking "
    "I was a squeaky toy."
)


def main() -> None:
    import os

    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
