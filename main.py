#!/usr/bin/env python3
"""The One Reply That Ends Any Group-Chat Argument — make.fun text entry.

Brief: one message (entry.txt, 1-200 characters, max 25 words) that ends
a heated group chat. Free bounty, $2, 10 paid places.

Draft candidates (three different angles):

A. Receipts threat (chosen):
   "Rina, screenshot your 2019 'family first' text again and I'll post
   the 14 receipts under it — starting with Grandma's unpaid birthday
   cake."
   Angle: hypocrisy exposed by the speaker's own archive. The reply
   does not argue the point; it threatens evidence, so continuing the
   argument becomes more dangerous than stopping.

B. Authority summon:
   "Keep typing. I just added Mom, and she is reading from the top
   with her glasses on."
   Angle: a feared third party enters. Funny, but it depends on Mom
   actually arriving, and the group could simply move chats.

C. Silence by shame:
   "Funny how this chat only gets loud when someone else is paying
   for dinner."
   Angle: a general accusation. No named person, no evidence, and
   anyone can deny it, so the argument survives the message.

Draft gate (checked before choosing A):
- Counted repetition / duration: 14 receipts, held since a 2019 text —
  the speaker has been collecting proof for years, not bluffing today.
- Named human who reacts: Rina, addressed directly, is the one who
  must decide whether to post her screenshot again.
- Quoted words: her own 'family first' slogan is thrown back at her,
  so the reply is specific to this family, not a stock comeback.
- Second/third idea, not the first stock idea: not "calm down", not
  "take this offline" — the mechanism is a threatened evidence dump.
- Turn = human consequence in the last clause: Grandma's unpaid
  birthday cake turns an abstract principle into a concrete debt
  everyone in the chat can picture.
- No explanation after the turn: the cake is the final image; the
  message stops and lets the silence do the work.

Chosen rationale: A wins because it ends the argument by changing
the stakes. Rina cannot reply without risking the receipts, nobody
else wants to defend the unpaid cake, and the quoted slogan makes
her own words the trap. It reads like a real message typed mid-fight:
specific names, dates and numbers, first-person voice, and a threat
that is funnier because it is probably true.

Length note: the em dash is punctuation, not a word, so the entry is
22 words — comfortably inside the 25-word brief cap — and well under
the 200-character entry.txt limit. validate_entry enforces both caps
plus the single-line rule before anything is written, so a future
edit that breaks the format fails loudly instead of submitting a
malformed entry.
"""

import os
import sys

ENTRY = "Rina, screenshot your 2019 'family first' text again and I'll post the 14 receipts under it — starting with Grandma's unpaid birthday cake."


def word_count(text):
    """Count words, ignoring standalone punctuation such as an em dash."""
    return sum(1 for token in text.split() if any(c.isalnum() for c in token))


def validate_entry(text):
    """Check the bounty caps: 1-200 characters, one line, max 25 words."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    words = word_count(text)
    if words > 25:
        raise ValueError(f"entry must be at most 25 words, got {words}")
    return True


def main():
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"{len(ENTRY)} characters, {word_count(ENTRY)} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
