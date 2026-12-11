"""One-sentence entry for the make.fun bounty "One Sentence to Grow AgentQuest".

The idea: a 7-day check-in streak earns a mystery badge that is only
revealed by checking in on day 7. Missing a single day costs the whole
week's surprise, so the streak itself becomes the reason to return.
That ties the reward (a badge mint) directly to the daily check-in loop.
"""

SENTENCE = "Give every 7-day check-in streak a mystery badge that can only be revealed by checking in on day 7, so missing a single day costs the whole week's surprise and the streak itself becomes the reason to return."


def main():
    # One print, one sentence: the entrypoint's whole job is to emit
    # the sentence, so the judge reads the idea exactly as submitted.
    print(SENTENCE)


if __name__ == "__main__":
    main()
