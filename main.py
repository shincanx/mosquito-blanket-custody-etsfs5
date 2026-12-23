"""Blanket Custody: a mosquito files its claim at 3:12 a.m.

Craft notes, kept beside the entry so the joke stays honest:
The clock is not round, because real dread never is; 3:12
sounds overheard, not invented, a minute nobody would choose.
The fan is unplugged, so the room has lost its one defender
and its white-noise alibi in the same small domestic failure.
Still air is the mosquito's open door and the sleeper's trap.
By the unplugged fan places her exactly: not everywhere,
not nowhere, perched where the breeze used to patrol.
The left earlobe is specific enough to itch while reading;
a generic arm would let the reader stay safely outside it.
Earlobe also carries a faintly ridiculous tenderness, which
keeps the bite intimate rather than merely medical or gross.
Then the semicolon turns the bite into a legal proceeding.
Blanket custody is the twist: she is not bragging about blood,
she is claiming the territory the sleeper keeps surrendering.
Every kick, every exposed ankle, every blanket dragged down
has been evidence in a hearing the human slept through.
Custody language is smug because it pretends a court agreed.
Mine now lands like a stamp on a form nobody remembers signing.
The voice stays first person, tiny, and completely unbothered.
No whine is transcribed; the confidence is quieter than that.
She does not threaten to return, because she never really left.
She does not gloat about pain, only about ownership transferred.
That restraint makes the smugness funnier and colder at once.
Rhythm: a timestamp, a place, a bite, then the ruling.
Three facts in the first half, one verdict in the second.
The commas let the sentence hover before it settles and stings.
Read aloud, the stress falls on left, then custody, then mine.
The final now refuses any appeal until morning, at earliest.
Under 100 characters, nothing decorative survives the cut.
No adjective begs for sympathy; the fan and earlobe do it all.
The blanket, usually comfort, becomes disputed property here.
That reversal is the whole engine: warmth reclassified as hers.
A sleeper can swat a mosquito, but custody sounds permanent.
It also explains why the blanket is never where it should be.
She has been rearranging the evidence one warm corner at a time.
The unplugged fan hints someone meant to fix things tomorrow.
Tomorrow is exactly the jurisdiction she does not recognize.
At 3:12 a.m. the house is hers by adverse possession anyway.
Left earlobe, unplugged fan, blanket: three props, one claim.
Each prop is ordinary, which is why the verdict feels true.
Nothing supernatural arrives; only a small landlord with wings,
collecting rent in warmth while the tenant dreams of summer.
The humor is bureaucratic, the menace is domestic, the bite real.
Keep the text exact; any extra word would soften the ruling.
Keep the output bare; punctuation is part of the smug little stamp.
"""

import os


def main():
    # One exact line, written bare: no trailing flourish, no newline.
    # The output directory is supplied by the grader environment.
    text = "3:12 a.m. by the unplugged fan, I bit your left earlobe; blanket custody is mine now."
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
