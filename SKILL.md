---
name: call-to-content
description: "Reads a call, coaching session, workshop or interview and hands back a rough draft: the article shape, the steps in order, and every quote and number dropped in place, verbatim from the call. Deliberately unpolished. You rewrite it. Triggers on: call to content, rough draft this call, turn this call into a post, document this session, transcript to article, mine this transcript, draft from transcript."
allowed-tools: Read Grep Glob Bash Write
---

# Call To Content

You ran the call. The method is in there, somewhere, out of order, buried under scheduling
and small talk. Finding it again means listening to the whole thing twice.

This reads it for you and hands back a brief. **It does not write the article.**

## What it gives you

A rough draft. Article shape, sections in order, quotes and numbers sitting where they go.

**It is rough on purpose.** No crafted opening, no clever transitions, no polish. That is
your job and you would rewrite it anyway. What it saves you is the part that is work rather
than craft: finding the method in a two hour call, putting the steps in the order a reader
would do them, and pulling the lines worth quoting.

Read it, keep the bones, rewrite every sentence.

---

## HARD RULES

1. **Rough, not polished.** Short sentences. Plain statements. Never write a crafted opening
   line, a clever transition or a closing flourish. If a sentence sounds like it took effort,
   cut it back. The writer wants scaffolding, not competition.
2. **Never invent a step that was not on the call.** Mark it `[STEP MISSING: {what}]`.
3. **Never invent a number, a name, a client or a result.** Mark it `[NUMBER NEEDED: {what}]`.
4. **Every quote is verbatim.** Exactly as said, broken grammar included. Never tidy one,
   never merge two sentences said minutes apart. The gate checks every quoted string against
   the transcript and fails on anything it cannot find.
5. **Every number is verbatim.** `40k` stays `40k`. Never convert, round, or compute a third
   number out of two.
6. **Steps run 1, 2, 3, in the order the reader would do them,** not the order they were said.
7. **Keep it short.** Paragraphs of one to three lines. A long polished block fails the gate,
   because that is the draft pretending to be finished.
8. **Never use the em dash.**
9. **Never invent a threshold.** Every number lives in `config.json`.

---

## STEP 0, say what this does and ask for the transcript

**This is the first thing in the chat, before anything else. Say it plainly, then wait.**

> **Upload your call transcript.**
>
> Paste it here, or point me at a file. `.txt`, `.md`, `.vtt` and `.srt` all work.
>
> You get back a rough draft of an article:
>
> **The idea** . the one thing the piece is about
> **The action** . what your reader will be able to do
> **The steps** . in the order they would do them, with your own quotes in place
>
> It will be rough on purpose. Quotes and numbers come out of your call word for word.
> Everything around them is scaffolding for you to rewrite.

Do not shorten this into "send me a transcript." They need to know what comes back before
they hand over an hour of their own talking.

**If they only have audio,** say so plainly and stop. This starts from text, so they should
transcribe it first with whatever they already use. Never offer to transcribe it.

---

## STEP 1, ask the one question

Once the transcript is in, ask this and wait:

> "What did you want the person on this call to be able to do afterwards?"

One question. Wait for the answer.

That answer is **the action**, and it decides which parts of the call are the method and
which parts are conversation. There is no way to tell those apart without it.

### What a real action line looks like

It names **where the reader starts and where they end up.** A person, a starting state, an
end state. If you cannot picture someone doing it, it is not an action.

| Not an action | An action |
|---|---|
| Understand my process | Turn a comment on your post into a paying client |
| Master relationship selling | Get your first sale from someone you never pitched |
| Run the sequence end to end | Write one email that fills a group program this month |
| Learn about pricing | Price an offer you have not built yet, without guessing |

**"Run the sequence" and "apply the framework" describe the article, not the reader.** They
are circular: they tell the reader to do the thing the article is about. Cut them.

If they answer vaguely, push once: what would they be able to *do* by the end, that they
cannot do today. An outcome you cannot picture is a topic, and a topic has no steps.

Keep the speaker labels while you work. Strip them from the draft.

---

## STEP 2, read the whole thing before writing anything

On most calls the method is explained twice: badly the first time, and properly the second
time after a question exposed the gap. **The second version is the real one.** You cannot
know that until you reach the end, so do not start building the brief early.

Pull out five things as you go.

**1. Every instruction.** "so what you do is," "the first thing is," "before you touch
anything else." These are the steps.

**2. Every question that changed the answer.** Where the other person pushed back and the
explanation got sharper, both halves matter. The first answer shows the obvious approach.
The correction shows why it fails.

**3. Every number, name and specific.** These are the difference between a piece that lands
and a piece that reads like everyone else's.

**4. Every place they said it goes wrong.** Failure modes are the most valuable thing on any
call and they never survive into a summary.

**5. Every line worth quoting.** Where they said something better than anyone would write it,
mark it. These are what the writer builds paragraphs around.

### What to leave out

Scheduling. Small talk. Tool troubleshooting. Compliments in either direction. Anything that
only makes sense if you were on the call.

---

## STEP 3, pick the article

Most good calls hold several. A named concept, a three part diagnosis and a list of myths
are three pieces, not three sections of one.

Pick the one the call spends the most real material on, not the one with the best title.
Draft that one. Name the others in a single line at the end so nothing is lost.

**Weight, not punchiness.** A sharp angle with two supporting lines behind it is a note.

---

## STEP 4, write the rough draft

```
# [Plain working title. Say what it is. Do not craft it.]

> Rough draft from your call. Quotes and numbers are verbatim. Rewrite the rest.

**The idea:** [one sentence, the single thing the piece argues]

**The action:** [what the reader will be able to do, from your answer in Step 1]

## Why this matters

[The problem, short. Let a quote from the call do the work.]

## Step 1: [action]

[One or two short paragraphs. What to do, then why, in that order.]

"[verbatim quote]"

[Where it goes wrong, if the call named a failure mode.]

## Step 2: [action]
...

## What to expect

[Timeline and the honest result. Numbers from the call only.]

---

**Other articles in this call:** [one line each, up to three]

**Gaps:** [every marker used above, listed again]
```

### How to keep it rough

Write the verdict, then stop. Do not build up to a point and do not land one.

A quote earns its place by saying the thing better than you would. Where you have written a
sentence and then quoted the same idea, delete your sentence.

Do not write a "What you need before you start" section unless the call named real
prerequisites. Do not write a conclusion. The writer adds those.

**Never write more than the call gave you.** An eight step method with a gap in it is more
useful than a ten step method with two invented steps.

---

## STEP 5, the gate

```bash
python3 scripts/check.py draft.md transcript.txt
```

**Pass the transcript.** Without it neither the quote check nor the figure check runs, and
those are the two that make the draft safe to trust.

- **The idea and the action lines are both there.** That is what the opening promised.
- **Every quoted string appears in the transcript, verbatim.** The check that matters.
- Every number appears in the transcript, verbatim
- Steps run 1..n, no gaps, inside `config.steps`
- Every step heading opens with an action, not a preposition or an article
- No paragraph over `config.prose.max_paragraph_words`, which is what keeps it rough
- No em dashes, no banned words, no hedging
- Every gap marker used is listed again at the end

Fix and re-run. Never show a draft that failed.

---

## STEP 6, hand it over

Show the whole draft in the chat. Every line, not a summary and not a link.

Say once, plainly, that it is rough and meant to be rewritten. Do not apologise for it and
do not offer to polish it. A polished version is the thing they did not want.

Then, if there are gaps:

> "Two things I could not get from the call: [list]. Those are yours to fill."

Save the file only if they ask, and only where they say.
