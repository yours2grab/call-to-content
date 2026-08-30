# Call To Content, Product Log

---

## Purpose

Reads a call and hands back a rough draft of an article: the idea, the action, and the steps,
with every quote and number verbatim from the transcript.

## Who it is for

Writers who run calls. The method is in the recording, out of order, buried under scheduling
and small talk.

## The problem it solves

Finding the method again means listening to a two hour call twice. This does that part. The
writing stays theirs, which is why the draft is rough on purpose.

---

## Session Log

### 2026-08-28, v1.0 built overnight

- Rebuilt from `how-to-draft`. Four files, the leanest of the set
- Had no gate at all until one was built for it. `config.json` plus `scripts/check.py`
- **Verbatim quotes are stripped before the ban and length checks.** A banned word inside
  something they said is a fact about the call, not a defect, and people do not talk in 32
  word units

### 2026-08-30, rebuilt twice after testing

**First rebuild, it wrote the article.** Rejected: writers do not want a draft in a machine's
voice, they rewrite every line anyway.

**Second, it became an analyser.** Rejected as too much. Twelve sections of brief when they
wanted the shape.

**Third, the rough draft.** Article shape, quotes in place, deliberately unpolished. The gate
fails a paragraph over 45 words, so it cannot drift into writing the finished piece.

**Bugs found by testing on a real transcript, three of the same class:**

1. Step headings were scanned as figures. `## Step 4:` failed when the call had no 4 in it.
   The first test passed only because that transcript's timestamps contained every digit
2. The article regex had no dot and no k, so `3.7` was read as `3` and `7`. **Every decimal
   went unchecked.** Proved it by planting a fake 3.7 and watching it pass
3. `step 4` inside a gap marker was checked as a claim from the call

**And one worse:** the prose check was skipping every paragraph. Markdown written directly
under a heading starts with `##`, so the whole block got skipped. The check that stops it
drifting was dead. 0 of 23 paragraphs were being checked.

- **Rule 0 added:** `approved/` is voice only, never a story source. Rewriting the sample
  somebody pasted and handing it back is the most insulting thing the skill can do

### 2026-08-30, shipped

- Pushed to `yours2grab/call-to-content`, new repo so the older `call-to-content-skill`
  giveaway keeps working
- Page live at virgilbrewster.com/call-to-content-skill

## Open

- [ ] The older giveaway at /giveaway-call-to-content is a different product and still live
- [ ] Two real client call outputs sit in `giveaways/virgil/call-to-content/outputs/`. Not
  public, never committed, but they are dated client calls in a giveaway folder
