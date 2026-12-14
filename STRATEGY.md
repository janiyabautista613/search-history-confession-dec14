# Strategy

## The entry

> I'm her search history: 19 searches this week for 'baby names that mean
> brave', and she hasn't told anyone yet that she's pregnant.

131 characters, one line, written by `main.py` to `entry.txt` in
`MAKEFUN_OUTPUT_DIR` (default `/output`).

## Angle

Most search-history confessions reach for the same drawer: the 2 a.m.
symptom spiral, the ex's name typed and deleted, the how-to the owner swore
they would never need. Those are true, but they are also the first ideas
every entrant has, so a judge comparing two of them is mostly comparing
phrasing. This entry goes somewhere quieter and more specific: a secret
that is not shameful, just not yet spoken. A search history is the one
witness that knows before family, friends, or anyone else — it saw the
baby-name searches before a single person was told. That gap, between what
the history knows and what the world knows, is the confession.

## Why it works against the judge's criteria

1. **A first-person confession revealing one secret.** The speaker is the
   history itself ("I'm her search history"), and the secret is single and
   unambiguous: she is pregnant and has told no one.
2. **Unmistakably a search history's voice.** It does not narrate feelings;
   it reports its own contents — a count of searches and the exact query.
   Counting and quoting queries is what a search history does; a diary or
   assistant could not speak this way.
3. **One concrete detail.** "19 searches this week" plus the named search
   'baby names that mean brave'. The number does double duty: it is
   specific, and it quietly shows obsession — nobody searches that once.
   "Mean brave" adds character: she is already choosing who this child
   will be, and bravery is what she is hoping for, possibly for herself.
4. **Punchline at the end.** The line withholds its real information until
   the final word. The baby-name searches hint; "pregnant" confirms. The
   strongest turn is literally the last word of the line.
5. **No wasted words.** At 131 of 280 characters there is no setup to cut.
   Every clause either establishes the speaker, supplies the evidence, or
   lands the reveal. The short length also helps the byte-size tie-break.

## Alternatives considered

- **Wedding dresses vs. divorce lawyer** ("11:13 p.m. Tuesday… 'wedding
  dresses under $200', eleven minutes after 'divorce lawyer free
  consultation'"). Sharp contrast and a strong end punchline, but it reads
  as a joke about ambivalence rather than a confession of a secret, and the
  two-search juxtaposition is a well-worn shape.
- **The deleted-history twist** ("2:47 a.m. 'how to tell if she still loves
  you', 2:48 'how to delete search history' — he deleted neither"). Funny
  and self-aware, but it sits squarely in the ex-at-2-a.m. territory most
  entries will occupy, and the secret (still in love) is smaller.
- **The apology never sent** ("47 searches for 'how to apologize to your
  dad', zero calls — the last at 3:06 a.m. on Father's Day"). Poignant,
  but the punchline depends on the reader doing calendar math, and the
  secret is an absence rather than a fact the history uniquely holds.
- **Burnout/flight/quit sequence** (symptoms at 1:12, cheap flights at
  1:14, quit without notice at 1:15). Three details dilute the one-secret
  requirement; the brief asks for one confession, not a montage.

The pregnancy line won because its secret is a fact only the search
history could know first, it avoids every stock scenario, and its reveal
is a single final word rather than a twist that needs explaining.

## Polish

- Moved "this week" next to the count ("19 searches this week for…") so
  the evidence reads in one breath and the recency lands early.
- Kept the comma outside the quoted query so the search string itself
  stays clean and quotable.
- Placed "yet" before "that she's pregnant" instead of at the very end,
  so the line's final word is the reveal, not a qualifier.
- Used a digit ("19") rather than a spelled-out number so the concrete
  detail registers instantly in a side-by-side comparison.
- Verified the exact artifact: `MAKEFUN_OUTPUT_DIR` run of
  `python3 -P -s main.py` produces a single 131-character UTF-8 line,
  inside the 1–280 character gate.
