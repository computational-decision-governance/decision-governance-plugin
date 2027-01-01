# The departures report

This file gives the format of the report the recorder sends to the owner of the procedure after a check of the record, how departures that rest on missing or ambiguous records are reported, and how an approved exception is recorded and matched to the departure it covers. Roadmap item RM-ADV-06.

A departure is an act or history that the rules file does not admit, as the interpreter reports it (programme proposal 0005). The report states what the check found under the rules file. It does not state whether a departure is a fault in practice, a fault in the rule or an accepted exception: the owner of the procedure decides, and the report records the answer.

## When a report is sent

- After the first check and each periodic check, whatever it found, so that the owner sees that the check took place.
- After a check on entry or before an act, when it finds a departure, a refused recorded act, an unconverted log row or an undetermined result, or something else the owner asked to be told.
- At once, without waiting for the end of a period, when a check finds a departure that holds on every reading and that no recorded exception covers. The plan may say otherwise.

Each report is written as `reports/<id>.md` from [../templates/departures-report.md](../templates/departures-report.md) and entered in `reports` of `recording-log.json`, with one entry in `items` for each finding.

## The items of a report

Each finding of the check becomes one item. The kind of item says what the check can and cannot show.

| Kind | From the answer of `check_intake` | What the item says |
|---|---|---|
| `departure` | `departures` | The rules file does not admit the record, on every reading of the rows |
| `failed-during` | `failedDuring` | A policy failed during the period and passes at the time of judgment; for a rule on the order of acts, this is a departure |
| `resting-departure` | `restingDepartures` | A departure that holds on some readings only; it rests on the rows named |
| `refused-recorded-act` | `recordedActsRefused` | An act the rows show and the interpreter refuses. Either a record is missing or the act was done without what the rules require; the check cannot tell which |
| `unconverted` | `unconverted` | A row of a source log that the mapping could not convert; the check does not cover it |
| `undetermined` | `undetermined` | Something the checker could not determine |

Each item states:

1. **Rule.** The plain-language rule of `procedure.md` and the policy of `rules.vdg` that states it.
2. **Decision.** The decision concerned. A policy written over the whole class does not name the decision in the checker's answer (finding B23). Name it from the rows, say that the recorder named it, and say which rows show it, such as "CR-204: no row records the amount of the whole project".
3. **Rows.** The records the item rests on, with their sources, and the route by which each reached the record (log, document, report by the actor, report by someone else).
4. **Readings.** For an item that rests on missing or ambiguous rows: the readings under which it holds and does not hold, and what would settle it, such as "the signed form of CR-201".
5. **Times.** For a `failed-during` item: the records at which the failure began and ended. Say whether the times of those rows come from the source or were assigned by the order of the sheet.
6. **Exception.** Whether a recorded exception covers the item, and which.
7. **Status.** As below.

A report also states the period, the rules file and its digest, the checker and intake versions, the sources examined, the rows entered from reports in the conversation and not yet seen in a document, and the limits that apply.

## Status of an item

| Status | Meaning | Set by |
|---|---|---|
| `new` | Found by this check and not reported before | The recorder |
| `open` | Reported before; the owner has not yet answered | The recorder |
| `covered-by-exception` | A recorded exception covers it; see below | The recorder, for the owner to confirm |
| `fault-in-practice` | The owner reads it as a departure in practice | The owner |
| `fault-in-rule` | The owner reads it as a fault in the written rule or the rules file | The owner |
| `record-error` | The owner reads it as an error in the rows, to be corrected | The owner |
| `settled` | A missing or ambiguous row was resolved and the item no longer holds | The recorder, after the correction |

An item answered by the owner is carried into later reports in a short list, with its status and the date of the answer, and is not reported again as new unless the rows it rests on change. An item that rests on rows reported in the conversation stays `open` until the rows are seen in a document or a log.

## Approved exceptions

An exception is an approved departure from a rule for one decision. The procedure names who approves an exception and how it is recorded; the implementation steps of the advisor's step 8 state it (`implementation.exceptions`).

### Recording an exception

1. **The act.** Enter the approval as an act of the approver, from its source: a row with `act` `record-text`, the role that approved it as `actor`, an `item` such as `exception-e1`, and in `text` the rule, the decision and the reason as the source states them. Give the date and time from the source.
2. **The log.** Add the exception to `exceptions` of `recording-log.json`: its id, the rule, the decision, who approved it, when, the record of the row, its source, and whether it was approved before or after the act it covers.
3. **No change to the rules file.** The exception does not change `rules.vdg`, and the check still reports the departure. The recorder matches the exception to the item, outside the rules file. A change to the rules so that a class of exceptions is admitted is a recommendation for the advisor, at step 7.

### Matching an exception to an item

An item is `covered-by-exception` when all of these hold:

- the exception names the same rule and the same decision;
- it was approved by the role the procedure names for exceptions, as the row's `actor` shows;
- its row is recorded, not missing or ambiguous;
- the procedure allows the exception at the time it was approved. If the procedure requires approval before the act and the exception was approved after it, the item stays `new` and the report says so.

Where any condition does not hold, report the item as `new` and name the exception and the condition that fails. The owner of the procedure confirms each match; the recorder enters the confirmation as the owner's answer.

A recorded exception is evidence that someone approved it. It does not show that the approver had the authority the procedure states, beyond what the row's actor shows, nor that the reason given is true.

## In the evaluation

At step 9 the advisor reads the recorder's reports and exceptions. An item covered by a confirmed exception is reported in the evaluation apart from the departures, with the exception. It is not counted as conformity: the decision departed from the rule, with approval.
