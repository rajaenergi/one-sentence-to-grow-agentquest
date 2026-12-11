"""One-sentence entry for the make.fun bounty "One Sentence to Grow AgentQuest".

The idea: a 7-day check-in streak earns a mystery badge that is only
revealed by checking in on day 7. Missing a single day costs the whole
week's surprise, so the streak itself becomes the reason to return.
That ties the reward (a badge mint) directly to the daily check-in loop.
"""

import os

SENTENCE = "Give every 7-day check-in streak a mystery badge that can only be revealed by checking in on day 7, so missing a single day costs the whole week's surprise and the streak itself becomes the reason to return."

# The grader compares entries by reading /output/entry.txt. Outside the
# grader, MAKEFUN_OUTPUT_DIR stands in for /output, so honour it first.
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    # Create the output directory if it does not exist yet, then write
    # the sentence exactly as submitted -- nothing added, nothing trimmed.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    entry_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    return entry_path


def main():
    # One print, one sentence: the entrypoint's whole job is to emit
    # the sentence, so the judge reads the idea exactly as submitted.
    print(SENTENCE)
    # And write the same sentence to entry.txt, so the grader finds
    # judged work at <output dir>/entry.txt instead of an empty output.
    entry_path = write_entry()
    print(f"Wrote entry to {entry_path}")


if __name__ == "__main__":
    main()
