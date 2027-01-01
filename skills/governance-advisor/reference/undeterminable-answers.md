# Answers that cannot be determined

Some questions of the procedure cannot be answered from the material the client provides: a test question of a pattern, a fact about the process, the reading of a record, or a verdict that the checker leaves undetermined. This file states what the advisor does next. It fills gap 6 of programme proposal 0005.

## The rule

An answer that cannot be determined is never counted as yes or no. The advisor takes three actions, in this order, and stops at the first that settles the answer.

1. **Ask.** Ask the representative the question once, naming the person in the client who would know. Record the answer with its author and date, marked `reported`.
2. **Look for a record.** If a record would settle the question, name the record: its kind, where the client would keep it and the period it covers. Ask the client to provide it, or to say that it was searched for and not found, and where.
3. **Report as not determinable.** If neither settles the answer within the engagement, record the answer as `not-determinable`, with what was asked, what was searched, and what would determine it.

The advisor does not infer an answer from the absence of information. That no document mentions a practice is not evidence that the practice is absent. That no record of an act was found is not evidence that the act did not take place.

## Effect on findings

- A pattern finding is `not-determinable` when an answer that decides it is not determinable. A pattern finding is not `absent` on the ground that no information was found.
- A departure that rests on a missing or ambiguous record is reported as resting on that record, with the readings under which it holds and does not hold.
- A verdict of `check` that is `undetermined` is reported with what the checker could not decide. It is not counted as compliance or as departure. It is passed to the client decision owner.

## Recording

Each open question is an entry in `advice-record.json` under `open_questions`:

| Field | What it holds |
|---|---|
| `id` | Q1, Q2, ... |
| `about` | The finding, rule, record or test it concerns |
| `question` | The question as asked |
| `actions` | Each action taken (`ask`, `look-for-record`, `report-not-determinable`), with its date and result |
| `status` | `open`, `answered` or `not-determinable` |
| `would_determine` | For `not-determinable`: what would settle the answer |

The open questions are listed in `procedure.md` under its limits, so that the people who apply the procedure can see what the advice did not settle.

## When to stop asking

Ask each question once. If the representative does not know and names no one who would, go to the next action. Do not hold the engagement for a question the client cannot answer. Record it and continue, unless the client decision owner asks to wait.
