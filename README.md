# The One-Sentence Dev Horror Story

Entry for the make.fun bounty
[u-pad1221-the-one-sentence-dev-horror-story-767a61c9](https://make.fun/bounty/u-pad1221-the-one-sentence-dev-horror-story-767a61c9):
craft one horror story for developers, 200 characters or fewer, in a single
sentence.

## The entry

> At 3 a.m. the pager woke you for a service you deleted six months ago, and the logs showed it had never stopped running.

120 characters, one sentence. The nightmare is a real one every on-call
developer dreads: a zombie service — decommissioned on paper, still alive in
production, paging you in the middle of the night — and the scare lands in
the second clause, when the logs prove it never stopped running.

## How it works

`main.py` (pure Python standard library, no dependencies) writes the sentence
to `/output/entry.txt`. The output is fully deterministic: the same sentence,
byte for byte, on every run.

## Drafting

- v1: "The 3 a.m. page was for a service you decommissioned six months ago, and the logs showed it had never actually stopped running." (127 chars)
- v2 (final): tightened the opening ("the pager woke you"), dropped "actually", and kept the chilling payoff — the logs show it never stopped running. (120 chars)
