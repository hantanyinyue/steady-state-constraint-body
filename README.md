# 稳态约束体 / Steady-State Constraint Body — inactive minimal kit

Not a release. A bench, offered free, for feedback.

## Three steps

1. **Paste** — append `CONSTRAINTS.md` to the end of your model call.
2. **Run** — `python3 check.py your_draft.txt` before handing anything over.
3. **Report** — paste the result back. Pass or fail, both are useful.

## What it catches

Shape, not truth: broken numbering, ragged tables, unclosed code blocks, one number carrying two values, unsourced claims ("studies show…"), filler sentences, over-long paragraphs.

On a deliberately dirty draft it reported 9 defects; on a clean one, 0.

## What it does not catch

Whether a claim is true. Whether a long multi-step run drifted. Whether an agent actually did what it says it did.

That gap is the point. This bundle is the inactive layer: static rules, one pass. The full form is a loop — step records, checkpoints, rollback when the account disagrees with the log. Activation supplies that, and it is not part of this bundle.

## Terms

`稳态约束体` stays in Chinese inside `CONSTRAINTS.md`. It is written for a model to read, not for a person; translating it loses the handle.

## Limits

One author, one synthetic test, no benchmark. If it misses something on your draft, say so — that is the whole request.
