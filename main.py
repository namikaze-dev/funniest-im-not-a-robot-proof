"""One-sentence proof of humanity for the robot test.

The proof is a single sentence of exactly 25 words, built around a
memory no machine would invent on its own: the writer once cried
over a gas station sandwich because it reminded them of their
grandma's cooking. That image does the work — a cheap sandwich, a
grandmother, tears in an unlikely place — and the punchline seals it
by pointing out that no robot has ever loved a sandwich that much.
It is specific instead of generic, emotional instead of technical,
and it fits in one breath, which is exactly what a human-proof line
should feel like. The sentence below is the entry, written to the
entry file when this script runs, and the guards keep it inside the
competition's 1-250 character gate with at most 25 words. The word
count guard matters most here: one word over the limit would make the
whole entry invalid, so the script refuses to write it at all.
"""

import os

MIN_LEN = 1
MAX_LEN = 250
MAX_WORDS = 25

# The proof itself: a gas station sandwich, grandma's cooking, and tears no robot would shed.
ENTRY = "I once cried over a gas station sandwich because it reminded me of grandma's cooking, and no robot has ever loved a sandwich that much."


def check_entry(text):
    """Reject anything outside the gate before it is written out."""
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"entry is {len(text)} chars, gate is {MIN_LEN}-{MAX_LEN}")
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"entry is {word_count} words, max is {MAX_WORDS}")
    if text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def write_entry():
    """Validate the sentence, then write it to /output/entry.txt."""
    checked = check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(checked)
    print(f"Wrote {len(checked)} characters to /output/entry.txt")


if __name__ == "__main__":
    write_entry()
