import os

SENTENCE = (
    "Turn every 7-day check-in streak into a shareable Passport badge "
    "with a one-tap invite whose pair reward unlocks only when the "
    "friend mints their badge and checks in three days running, so "
    "loyal users recruit minters who return daily."
)


def main():
    if not 1 <= len(SENTENCE) <= 240:
        raise ValueError("entry must be 1 to 240 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
