# Implementation steps and the evaluation plan

Steps 8 and 9 of the procedure. Step 8 sets out how the adopted change is put into force and how it is to be evaluated, before it is in force. Step 9 carries out the evaluation when the review date comes. Roadmap item RM-ADV-04.

The client implements the change. You write the implementation steps and the evaluation plan, and you carry out the evaluation when the client brings its records back. You do not change the client's documents or systems.

Terms: decision implementation (DGC-0046), governance intervention (DGC-0149), decision review (DGC-0047), decision quality (DGC-0050), outcome quality (DGC-0051), intended outcome (DGC-0012) and quality of intended outcomes (DGC-0052). Cite them with the concepts release.

## Why the plan comes before the change

Three reasons fix the order.

1. **Baseline.** A comparison needs records of decisions made before the change, gathered on the same terms as the records after it. Once the change is in force, the earlier state can only be reconstructed.
2. **Criteria fixed in advance.** If the measures are chosen after the results are seen, they can be chosen to fit the results. A plan recorded with its date, and changed only with a recorded reason, prevents that.
3. **Records from the first day.** Some measures need records that the old procedure did not keep, such as the intended outcomes stated at the time of a decision. They have to be kept from the date in force.

## Step 8. Implementation steps

Write one entry for each of the following in `implementation`, and the matching section of `procedure.md`.

| Part | What you write | Example (hypothetical) |
|---|---|---|
| Adoption | Which body adopts the change, under which of the client's own rules for changing its governance, and by what act | The board amends the policy on the audit committee's recommendation, by resolution |
| Changes | Each document and passage that changes, the new text or a reference to it, and who makes the change | Policy point 3, new text in `procedure.md` section 6; company secretary |
| Date in force | The date, or the act that sets it | The first day of the month after the resolution |
| Transition | Which rules apply to decisions in progress on the date in force | Requests entered before the date follow the old rules until approved |
| Records from the first day | For each rule and each measure of the evaluation plan: the record that shows it, who makes it, where it is kept, and the fields it needs so that the intake format can read it | The register gains a column for the amount of the whole project |
| Who records | Whether each record is made by the person who acted, by another person, or read from a source system | Approvals read from the signed forms, not entered by the approver |
| Exceptions | Who approves an exception to a rule, whether before or after the act it covers, and how it is recorded, so that a departure it covers is reported as covered and not as open | Recorded in the register with the approval of the chair of the audit committee |
| People informed | Who must know the change before the date in force, by role | Sponsors, procurement, the deputy |
| First check | A check of the first records soon after the date in force, through `check_intake`, to find records that are not being kept. It tests the recording, not the change | After the first five requests, or three months |
| Review | The review date, who carries out the evaluation, and the evaluation plan | Twelve months after the date in force |

Where the client has no rule for changing its governance, record that and ask the client decision owner who has the authority to adopt the change. Do not assume it.

The first check is not an evaluation. Its results may change how records are kept; they do not change the evaluation plan.

The governance recorder skill keeps the records from the date in force, if the client uses it. It reads `implementation` from the advice record to write its recording plan: the records and who makes them, the exceptions, the first check and the review date. Write those parts so that the recorder can follow them without asking again: name the source of each record, who makes it, and whether it can be exported as a log from a source system. The recorder's sheets are then the records of the period at step 9.

## The evaluation plan

The plan is written at step 8 and confirmed by the client decision owner before the date in force. Record it in `evaluation_plan`, with the date it was confirmed.

### What the plan states

1. **Questions.** What the evaluation is to answer, in terms of the objectives of step 1, for example "Are requests approved by the approver the policy names for the whole project?".
2. **Baseline.** The records of decisions before the change: their period, their sources and their coverage, as gathered at step 5. Where step 5 was skipped, state that there is no baseline and what the evaluation can then show.
3. **Decision-quality measures.** For each objective that concerns how decisions are made: what is measured for each decision, from which record, judged on what was on record at the time of the decision, and what counts as not determinable.
4. **Outcome-quality measures.** For each objective that concerns results: what outcome is observed for each decision, from which source, and from when it can be observed. Outcomes of a decision may become observable only after the review date; say which (PROP-0148).
5. **Intended outcomes.** Which intended outcomes each decision records when it is taken, so that the review can compare actual with intended outcomes, and judge the quality of the intended outcomes apart from what happened (PROP-0150).
6. **Who evaluates.** A person or body other than those who apply the procedure. Name whether you, the advisor, prepare the evaluation, and who reviews it.
7. **Decision rule.** What result would lead the client decision owner to keep the change, amend it or withdraw it. State it before the results are known.
8. **What the evidence can show.** The number of decisions expected in the period, and what that number allows. A before and after comparison without a comparison group cannot separate the effect of the change from other changes in the period. Record other changes that the client expects, such as a new approver or a change of volume.

### Decision quality and outcome quality kept apart

Decision quality is judged on the decision as it was made: the information on record, the authority of who decided, the reasoning recorded and the conformity to the rules at the time. Outcome quality is judged on what followed. The two are measured from different records and reported in separate columns.

- A decision is not judged poor because its outcome was poor, or good because its outcome was good. Outcomes depend on events that the decision did not control (outcome uncertainty, DGC-0053).
- Information that became known after a decision is marked as such and is not used to judge that decision.
- The criteria are those of step 1, as confirmed, with any change recorded with its date. A criterion changed after the decision is not applied to it without saying so (PROP-0149).

The review reports each decision in one of four cells:

| | Outcome desirable | Outcome not desirable | Outcome not yet observable |
|---|---|---|---|
| Decision meets the criteria | | | |
| Decision does not meet the criteria | | | |
| Not determinable | | | |

A count of decisions in each cell describes the period. It does not show that the change caused the counts.

### Conformity is one measure, not the evaluation

`check_intake` on the records of the period gives the departures from `rules.vdg`. It shows whether the procedure was followed, as far as the records show. It does not show whether the procedure leads to good decisions. The plan therefore uses conformity as one decision-quality measure among those that the objectives call for.

## Step 9. Evaluate the change

When the review date comes, the client brings `advice-record.json` and the records of the period.

1. **Plan.** Read `evaluation_plan`. Tell the client whether it was changed after the date in force, and why. Do not change it now without recording the change and its reason.
2. **Records.** Enter the records of the period in the intake format, as at step 5, with missing and ambiguous records marked. State the sources searched. Where the governance recorder kept the record, use its sheets and logs, read its `recording-log.json` for the corrections made, the approved exceptions and the owner's answers to its reports, and say which rows were entered from reports in the conversation rather than from documents or logs. A departure covered by a confirmed exception is reported apart from the other departures, with the exception; it is not counted as conformity.
3. **Conformity.** Run `check_intake` on the records of the period under `rules.vdg`. Report departures, departures that rest on records, refused recorded acts and coverage, as at step 5. Where the baseline was checked under `rules-current.vdg`, keep the two results apart: they were judged under different rules.
4. **Decision quality.** For each decision of the period, apply each decision-quality measure of the plan to what was on record at the time. Mark each result `met`, `not-met` or `not-determinable`, with its record.
5. **Outcome quality.** For each decision, record the observed outcomes from the sources the plan names, or that they are not yet observable. Compare them with the intended outcomes recorded at the time.
6. **Four cells.** Place each decision in the table above.
7. **Comparison with the baseline.** Compare the period with the baseline on the same measures. State the number of decisions on each side and the other changes in the period. Do not state that the change caused a difference.
8. **Decision rule.** Apply the decision rule of the plan to the results. Where a condition of the rule rests on a measure that is not determinable for some decision, the rule's result is not determinable until that measure is established; say which record would settle it. The client decision owner may still decide, and that decision is recorded apart from what the rule gives.
9. **Report.** Write `evaluation.md` from [../templates/evaluation.md](../templates/evaluation.md). Separate what was observed, what you interpret and what the decision rule of the plan gives. Any proposal for a further change is a recommendation for a new engagement from step 3 or step 6, not part of the evaluation.

**Confirm.** The client decision owner receives the report and decides, under the decision rule of the plan, whether to keep, amend or withdraw the change. Record the decision in `evaluation`.

**Limits.** The records show what was recorded. A decision that met the criteria on record may not have met them in fact, and the reverse. A small number of decisions supports a description of each, not a rate. The evaluation is prepared by an AI agent; the plan names who reviews it.
