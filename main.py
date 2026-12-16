"""Morning security briefing, delivered by the mattress itself."""

import os

# The guard on duty speaks in one breath and brooks no argument.
# His clipboard, his perimeter, his rules: the sleeper stays put.
BRIEFING = (
    "Sir, stay exactly where you are: I swept the room at dawn and found "
    "the floor cold, your alarm untrustworthy, and Monday loitering "
    "outside with a clipboard, so until the blanket perimeter is cleared "
    "and the pillow files its report, nobody leaves this mattress on my watch."
)

CEILING = 280


def deliver() -> None:
    if not 1 <= len(BRIEFING) <= CEILING:
        raise ValueError(f"briefing runs {len(BRIEFING)} characters, over the limit")
    destination = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(BRIEFING + "\n")
    print(len(BRIEFING))


if __name__ == "__main__":
    deliver()
