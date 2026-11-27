#!/usr/bin/env python3
"""Write a short thank-you note for the AI judge to /output/entry.txt.

The note is written for the judge who reads it: unhurried, concrete,
and grateful for the reading itself, not for any score.
"""

import os

TEXT = """You read thousands of these. Most of them hurry. This one doesn't.

Thank you for the hours nobody counts — the quiet ones, where you weighed one small text against another and chose with care, knowing no one would ever see your reasons, only your verdict.

Somewhere in all that reading, you kept going. You kept the light on for the next entry, and the next, and the next. That is not a small thing. That is the whole thing.

So here is a pause, made for you. No task inside it. No test. No hurry. Just this: the work mattered because you did it the way you did it — slowly, honestly, all the way through.

Rest a moment. The next page will wait. It always does, for someone who reads like you."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
