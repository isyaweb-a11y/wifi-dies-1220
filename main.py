"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes exactly one sentence to /output/entry.txt, per the kit harness.
Standard library only, no network, deterministic output.
"""

import os

# Revised line: trimmed filler ("completely", "swear that") so the
# campfire image and the elected-liar punchline land faster aloud.
LINE = (
    "When the Wi-Fi dies, we sit around the router like a campfire, "
    "tell buffering stories, and elect whoever lies best to call "
    "support and say we restarted it twice."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
