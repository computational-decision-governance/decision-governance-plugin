# Decision procedure for {{class of decisions}}

{{Draft number}} · {{date}} · Prepared for {{client decision owner}}

## Status of this document

This is a recommendation. It does not bind {{client}} until {{client decision owner}} adopts it. It was drafted with {{representative, by role}} by an AI advisor following the advisory procedure of the decision governance advisor, skill version {{skill version}}. The answerable person for the advice is {{answerable person}}.

Component versions used: concepts release {{version}}, pattern catalogue v{{version}}, VDG Draft 4 at revision {{revision}}, VDG checker {{version}}. Identifiers such as DGP-013 refer to entries at https://decisiongovernance.ivanjureta.com/id/.

## 1. Summary

{{What the procedure keeps, what it changes and why, in three to five sentences. Name the findings and departures that the changes address.}}

## 2. Scope

{{The class of decisions, from which act to which act. Whether this is an implementation or a change of governance (DGC-0015). What the procedure does not cover.}}

## 3. Criteria for judging decisions

{{The objectives O1, O2, ... as confirmed, each with who stated it. Each recorded disagreement, with its authors, marked as not resolved where it was not.}}

| Id | Criterion | Stated by |
|---|---|---|

## 4. Roles

| Role | Holder | Responsibility in this procedure |
|---|---|---|

## 5. The procedure

{{The steps people follow, in order, in plain language. One act per step: who does what, when, and what is recorded.}}

## 6. Rules

These are the rules as {{client decision owner or representative}} confirmed them in plain language. The same rules are in the file `rules.vdg`, which can be checked mechanically. {{Representative}} also confirmed a readback of `rules.vdg`: each of its policies written back in plain language from the file. {{Differences the readback found and how each was settled, or that it found none.}}

| Id | Rule | In `rules.vdg` | CDG basis |
|---|---|---|---|

{{Rules that could not be written in `rules.vdg`, each with the reason.}}

### Setup acts

{{The acts, in the text syntax of VDG Draft 4 S.9, that every history of this procedure starts with: grants of authority, bodies and their rules, norms. Actors named by role.}}

## 7. Readings chosen where the text was unclear

| Id | Question | Reading chosen | Readings not chosen |
|---|---|---|---|

### Second rules file

{{Who wrote the second rules file and from what material, without seeing rules.vdg. The readings it raised that the first did not. The test histories on which the two files gave different verdicts, and how each difference was resolved. If no second rules file was written, say so and why. Two agents of the same model can make the same error; agreement between the files is limited evidence.}}

## 8. Test cases

{{Representative}} stated the expected result of each case before the rules were checked. The check was run by the VDG checker {{version}} through the MCP server of the Decision Governance site.

| Id | Case | Expected | Checker gives | Agrees |
|---|---|---|---|---|

Passing these cases shows how the rules behave in these cases. It does not show that people will follow the rules or that decisions will improve.

## 9. Why these changes

**Findings.** {{Each finding that the client selected, with its pattern and catalogue version. An absent pattern is a description, not a defect. Findings that could not be determined, and why.}}

**Departures.** {{Departures of practice from the rules found in the records released, with the records they rest on. Leave out if step 5 was skipped, and say why.}}

**Mechanism.** {{How each change works and how it bears on which criterion.}}

**Evidence.** {{The kind of evidence for each mechanism: effect records of the patterns, published research, a DGC proposition, a DGSF estimate for a benchmark mechanism, or the advisor's judgement. For each effect record cited: what the source compared and reported, under which conditions, and its match to the pattern. Say that the records were coded by AI agents from abstracts, have had no review by a person, and are not summed. A pattern with no record is not shown to have no effect.}}

**Options not adopted.** {{Each option in the options table that was not adopted, including no change, with what it would have served and traded off.}}

## 10. Implementation

{{Who adopts the change, under which rule for changing governance, by what act. Each document and passage that changes, and who changes it. The date in force or the act that sets it. Which rules apply to decisions in progress. How an exception is approved and recorded. Who is informed. The first check of the records after the date in force, which tests the recording and not the change.}}

| Record | Kept by | Where | Made by |
|---|---|---|---|

## 11. Evaluation plan

{{Confirmed by client decision owner on date, before the date in force. The questions. The baseline: period, sources, coverage. The review date and who evaluates.}}

**Decision quality (DGC-0050).** {{Each measure, its criterion in section 3 and the record it is read from. Judged on what was on record when each decision was taken.}}

**Outcome quality (DGC-0051).** {{Each outcome observed, its source and from when it can be observed. The intended outcomes each decision records when it is taken.}}

**Decision rule.** {{What result would lead to keeping, amending or withdrawing the change.}}

**What the evidence can show.** {{The number of decisions expected. A before and after comparison without a comparison group cannot separate the effect of the change from other changes in the period. Other changes expected in the period.}}

## 12. Limits

{{The description of current practice rests on the material released; a practice absent from it may still exist. The rules were written by an AI agent and confirmed in plain language. The patterns cited are candidates without external human validation. Open questions that the advice did not settle.}}

## 13. Decision of {{client decision owner}}

☐ Adopt ☐ Adopt with amendments ☐ Do not adopt

Name:

Signature:

Date in force:

## Files that accompany this document

- `rules.vdg`: rules {{R-numbers}}, for mechanical checking.
- `advice-record.json`: the findings, confirmations and choices of the engagement, to continue in a later session.
- `T1.json` to `T{{n}}.json`: the test histories.
- `rules-current.vdg`: the rules in force before the change, if the rules were amended.
- `rules-second.vdg`: the second rules file of the rule-writing loop.
