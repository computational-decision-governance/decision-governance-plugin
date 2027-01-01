# Objectives form

The objectives form records what the client wants decisions in the class to achieve, the constraints the procedure must respect, and any disagreement about them. It is completed at step 1 and kept in `advice-record.json` under `objectives` and `constraints`. The objectives define what decision quality (DGC-0050) means for this engagement, and the evaluation of a change is later judged against them.

## Objectives

One entry per criterion. Number them O1, O2 and so on.

| Field | What it holds |
|---|---|
| `id` | O1, O2, ... |
| `criterion` | One sentence, in the client's words, stating what a good decision in the class achieves, such as "errors in a request are caught before money is committed" |
| `stated_by` | The role of the person who stated it, and through whom |
| `date` | When it was stated |
| `indication` | What would show, for one decision, whether the criterion was met, as the client describes it. Leave it empty if the client cannot say |
| `disagreements` | Each different view of the criterion, with its author and date. The advisor records disagreements and does not resolve them |
| `changes` | Each later change to the criterion, with its date, author and reason |
| `confirmed` | Who confirmed the criterion for the engagement, and when |

Ask for each criterion separately. If the client names several in one sentence, split them and ask the client to confirm the split.

Keep two distinctions in the wording:

- A criterion about the decision, judged on the information available when it was taken, is not a criterion about the outcome. Ask which of the two the client means. Where the client names an outcome, such as "projects come in on budget", record it and ask what the client would want a decision to have taken into account for that outcome.
- An intended outcome of the procedure is not an actual outcome. Record intentions as criteria; actual outcomes are evaluated later.

The advisor does not add criteria of its own and does not rank the client's criteria. If the client ranks them, record the ranking and who gave it.

## Constraints

One entry per constraint, numbered K1, K2 and so on.

| Field | What it holds |
|---|---|
| `id` | K1, K2, ... |
| `constraint` | What the procedure must respect: a law, a regulation, a contract, a budget, a time limit, a system the client will not change |
| `source` | Where it is stated, or who stated it |
| `firm` | Whether the client treats it as fixed (`true`) or as open to change (`false`) |

## Confirmation

The client decision owner, or the representative the owner names, confirms the list of objectives and constraints at the end of step 1. A disagreement that remains is confirmed as recorded, not as resolved.
