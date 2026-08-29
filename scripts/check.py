#!/usr/bin/env python3
"""Gate for the call-to-content brief.

The two checks that matter are the quote check and the figure check. Everything
a writer will lift straight out of this brief has to be provably in the call.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(HERE, "..", "config.json"), encoding="utf-8"))

FAILS = []


def f(kind, msg):
    FAILS.append((kind, msg))


def norm_num(x):
    return x.lower().replace("$", "").replace(",", "").rstrip(".")


def norm_text(s):
    """Fold away everything that is formatting rather than words."""
    s = s.lower()
    for a, b in [("’", "'"), ("‘", "'"), ("“", '"'),
                 ("”", '"'), ("—", " "), ("–", " ")]:
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s)
    return s


def check(brief_path, transcript_path=None):
    raw = open(brief_path, encoding="utf-8").read()
    tr = open(transcript_path, encoding="utf-8").read() if transcript_path else None

    # ---- 1 steps run 1..n, in order, within bounds
    nums = [int(n) for n in re.findall(r"^##\s+Step\s+(\d+)\s*:", raw, flags=re.M)]
    if not nums:
        f("no_steps", "no '## Step N:' headings found")
    else:
        if nums != list(range(1, len(nums) + 1)):
            f("step_order", "steps are %s, expected 1..%d" % (nums, len(nums)))
        lo, hi = CFG["steps"]["min"], CFG["steps"]["max"]
        if len(nums) < lo:
            f("too_few_steps", "%d steps, minimum %d" % (len(nums), lo))
        if len(nums) > hi:
            f("too_many_steps", "%d steps, maximum %d. Step %d is likely the seam"
              % (len(nums), hi, hi // 2))

    # ---- 2 every step heading opens with an action
    if CFG["headings"]["require_action_verb"]:
        for head in re.findall(r"^##\s+Step\s+\d+\s*:\s*(.+)$", raw, flags=re.M):
            first = re.sub(r"[^a-z]", "", head.strip().split(" ")[0].lower())
            if first in CFG["headings"]["banned_openers"]:
                f("topic_heading",
                  "'%s' opens with '%s'. Name the action, not the topic" % (head.strip(), first))

    # ---- 4 the draft keeps the promise made in the chat: idea, action, steps
    for label in ("The idea:", "The action:"):
        if not re.search(r"\*\*%s\*\*\s*\S" % re.escape(label), raw):
            f("missing_promise",
              "no '**%s**' line. The opening told them they would get one" % label)

    m = re.search(r"\*\*The action:\*\*\s*(.+)", raw)
    if m:
        line = m.group(1).strip().lower()
        for v in CFG["action_line"]["vague_openers"]:
            if line.startswith(v) or (" " + v + " ") in (" " + line):
                f("vague_action",
                  "'%s' in the action line. Name where the reader starts and ends up, "
                  "not what the article covers" % v)
                break

    # ---- 5 every quoted string is in the transcript, verbatim
    if tr is not None and CFG["quotes"]["verbatim_only"]:
        tr_n = norm_text(tr)
        seen = set()
        for q in re.findall(r'"([^"\n]{%d,})"' % CFG["quotes"]["min_length"], raw):
            if "[" in q or "]" in q:      # a placeholder, not a claim
                continue
            for part in re.split(r"\s*\.\.\.\s*", q):
                part = part.strip()
                if len(part) < CFG["quotes"]["min_length"] or part in seen:
                    continue
                seen.add(part)
                if norm_text(part) not in tr_n:
                    f("invented_quote",
                      "not in the transcript, verbatim: \"%s\""
                      % (part[:70] + ("..." if len(part) > 70 else "")))

    # ---- 6 every figure is in the transcript, verbatim
    if tr is not None and CFG["figures"]["verbatim_only"]:
        tr_n = {norm_num(x) for x in re.findall(r"\$?\d[\d,.]*k?%?", tr)}
        tr_flat = norm_num(tr)
        # Step numbers are the draft's own structure, not a claim from the call.
        # Any "step N", in a heading or as an inline cross-reference, points at
        # this draft's own structure rather than at something said on the call.
        scan = re.sub(r"(?i)\bstep\s+\d+", "step", raw)
        # The trailing "Other articles" line names angles, not claims from
        # the call, so it never gets figure-checked.
        scan = re.sub(r"(?im)^\*\*Other articles in this call.*$", "", scan)
        scan = re.sub(r"^\s*\d+\.\s", "- ", scan, flags=re.M)
        for m in re.findall(r"\$?\d[\d,.]*k?%?", scan):
            if norm_num(m) not in tr_n and norm_num(m) not in tr_flat:
                f("invented_figure",
                  "'%s' is not in the transcript. Quote the number as it was said" % m)

    # ---- 7 keep it rough
    cap = CFG["prose"]["max_paragraph_words"]
    body = re.sub(r'"[^"\n]*"', " ", raw)          # quotes are theirs, not your prose
    for para in re.split(r"\n\s*\n", body):
        # A heading glued to its paragraph with no blank line is still a
        # paragraph. Skipping the whole block on a leading "#" made this check
        # dead for the normal markdown style.
        kept = [ln for ln in para.split("\n")
                if not ln.lstrip().startswith("#")
                # The spine is a list of "Step 3: do the thing" lines with no
                # bullet markers. It is not a paragraph of prose.
                and not re.match(r"^\s*Step\s+\d+\s*:", ln, flags=re.I)]
        p = "\n".join(kept).strip()
        # List markers only. "**Bold lead-in.** then prose" is still prose.
        if not p or re.match(r"^\s*[-*+]\s", p) or p[0] in ">|`":
            continue
        if re.match(r"^\s*\d+\.", p):
            continue
        words = len(p.split())
        if words > cap:
            f("too_polished",
              "a %d word paragraph, limit %d. Keep it rough: '%s...'"
              % (words, cap, " ".join(p.split()[:9])))

    # ---- 8 banned words and patterns, outside quotes
    for w in CFG["banned_words"]:
        if re.search(r"\b%s\b" % re.escape(w), body, flags=re.I):
            f("banned_word", "'%s'" % w)
    for name, pat in CFG["banned_patterns"].items():
        if name.startswith("_"):
            continue
        if re.search(pat, body):
            f("banned_pattern", name)

    # ---- 9 gaps are marked and listed again at the end
    tail = raw.split("**Gaps:")[-1] if "**Gaps:" in raw else ""
    for pat in CFG["markers"]["patterns"]:
        used = len(re.findall(re.escape(pat), raw))
        in_tail = len(re.findall(re.escape(pat), tail))
        if used and not in_tail:
            f("unlisted_gap", "'%s' used in the body but not listed on the Gaps line" % pat)

    return FAILS


def main():
    if len(sys.argv) < 2:
        print("usage: check.py brief.md [transcript.txt]")
        sys.exit(2)
    tr = sys.argv[2] if len(sys.argv) > 2 else None
    fails = check(sys.argv[1], tr)
    if fails:
        print("CHECK FAILED  %d fail(s):" % len(fails))
        for kind, msg in fails:
            print("  %-20s %s" % (kind, msg))
        sys.exit(1)
    n = len(re.findall(r"^##\s+Step\s+\d+\s*:", open(sys.argv[1], encoding="utf-8").read(), flags=re.M))
    extra = ", every quote and figure verbatim" if tr else " (no transcript: quotes and figures unchecked)"
    print("CHECK OK  %d steps, in order%s." % (n, extra))


if __name__ == "__main__":
    main()
