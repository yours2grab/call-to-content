# Call To Content

Reads a call and hands back a **rough draft**. Article shape, quotes in place, deliberately unpolished. You rewrite it.

You ran the call. The method is in there, out of order, buried under scheduling and small
talk. Finding it again means listening to the whole thing twice. This does that part.

## Why it stays rough

A polished draft in a machine's voice is worth less to you than the bones, because you will
rewrite every line anyway and fight the phrasing the whole way.

So it does the part that is work rather than craft: finding the method in a two hour call,
putting the steps in the order a reader would do them, and dropping the quotable lines where
they go. No crafted openings, no clever transitions, no closing flourish. Those are yours.

The gate fails a paragraph that gets too polished, on purpose.

## What you get

It opens by asking for your transcript and telling you exactly what comes back:

- **The idea** . the one thing the piece argues, in a sentence
- **The action** . what your reader will be able to do
- **The steps** . in the order they would do them, with your own quotes in place

Plus the failure modes your call named, sitting inside the step they belong to. The gaps,
marked and never filled in for you. And the other articles hiding in the same call, one line
each, so nothing is lost.

## The guarantee

Everything you can lift straight out of the draft is checked against the transcript before
you see it.

- **The idea and the action are always both there.** That is what it promised you.
- **Every quoted string must appear in the call, verbatim.** A tidied quote fails. A quote
  that merges two sentences said minutes apart fails. Nothing invented survives.
- **Every number must appear in the call, verbatim.** `40k` does not become `$40,000`, and
  two numbers are never combined into a third.
- Steps run 1, 2, 3 with nothing missing, and every step heading names an action.
- A paragraph over the word cap fails the gate. Rough is the point.

## Install

Unzip, then in Claude Code: Open folder, pick the unzipped folder.

Or drop it in `~/.claude/skills/call-to-content/`.

## Use it

Say **call to content**, or **rough draft this call**, or **draft from transcript**.

It asks for your transcript first, and tells you what it will hand back before you upload
anything. Paste it in, or point it at a `.txt`, `.md`, `.vtt` or `.srt` file.

Then it asks one question: **what did you want the person on this call to be able to do
afterwards?** That answer becomes the action, and it is what separates the method from the
conversation. There is no way to tell those apart without it.

No accounts. No API keys. No transcription service. It starts from text, so if you only have
audio, transcribe it first with whatever you already use.

## Run the gate yourself

```bash
python3 scripts/check.py draft.md transcript.txt
```

Pass the transcript. Without it the quote and figure checks do not run, and those are the
two that make the brief safe to trust.

## Tuning

Every threshold lives in `config.json`: how many steps count as a method, how long a prose
block can get before it counts as writing, the banned word list. The list ships nearly empty.
Add your own tells.
