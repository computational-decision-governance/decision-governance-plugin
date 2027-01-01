# When checks run and how

This file says when the recorder checks the record, how each check is made with the connector, how to read the answer, and what is reported. Roadmap item RM-ADV-05. The report to the owner of the procedure is given in [departures-report.md](departures-report.md) (RM-ADV-06).

Every check sends the rules file of the procedure in force (`rules.vdg`, with the digest named in the plan) and the rows it needs. Record each check in `checks` of `recording-log.json`: its kind, when it was run, who asked, the rules file digest, the rows or history sent, the tool, the checker and intake versions in the answer, the verdict and the parts of the answer that matter.

## The five kinds of check

| Kind | When | Asked by | Tool | What it tests |
|---|---|---|---|---|
| Before an act | When a person asks whether an act they are about to take conforms | The person who would act, or the owner of the procedure | `check` | Whether the act would be refused or would depart from a rule, on the record as it stands |
| On entry | After the rows of each act are entered | You | `check_intake` | Whether the interpreter accepts the rows, so that an entry error is found while the source is at hand |
| First check | At the time the implementation plan sets, such as after the first five decisions | You, for the owner of the procedure | `check_intake` | Whether the records the procedure needs are being kept. It tests the recording, not the change |
| Periodic | At the interval the plan sets, and at the end of each period of the record | You, for the owner of the procedure | `check_intake` | Departures, refused recorded acts and undetermined results in the period |
| Review | At the review date of step 8 | The advisor, at step 9 | `check_intake` | The conformity measure of the evaluation; the advisor skill carries it out with this record |

Run a check on entry each time; the others as the plan says. A check is not an act of the procedure and is not entered in the acts sheet.

## A check before an act

A person may ask, for example, "May I raise the order for CR-202 now?" or "May the deputy approve CR-201?". The connector's `check` judges a history; it does not judge one act by itself. So:

1. Call `check_intake` with `full: true` and `each: true` on the record as it stands, with the rows up to the time of the question.
2. Take the history it returns. If the record has missing or ambiguous rows, it returns one history for each reading; check the act under each, or resolve the rows first.
3. Append the proposed act as an attempt, with the time it would take place and the role that would perform it. Where the act needs other acts first, such as a grant of authority before an approval, append them in order and say so.
4. Call `check` with `each: true` on the rules file and that history.
5. Read the last attempt and the departures.

| What `check` gives for the proposed act | What you tell the person |
|---|---|
| The act is accepted and no policy fails | The rules file admits the act on the record as it stands |
| The act is accepted and a policy fails at it | The act would depart from the rule the policy states. Name the rule in plain language and what would make it conform, such as recording the absence first |
| The act is refused, with a code | Under the rules the act would take no effect. Give the code in plain words, for example `APPROVALS_REQUIRED`: the request has no approval yet; `REVIEWER_REQUIRED`: this role is not the approver named for this request; `PRINCIPAL_REQUIRED`: an AI agent may not approve or order in its own name; `PROVENANCE_REQUIRED`: content from an AI agent needs its provenance |

The person decides whether to act. You do not block the act and you do not take it. If the person acts, record the act when it is reported, as for any other.

The answer holds only on the record as it stands. If another act is recorded first, or a row is corrected, the answer may change. An act that took place and is not yet recorded is not seen. Say this when you give the answer.

A check before an act through the connector rebuilds the history from the client's rows. It is not the `check` operation of VDG's agent interface v0.1, which a host system with a live VDG model would offer; the site does not provide that operation.

## A check of the record

For the check on entry, the first check, periodic checks and the review:

1. Send `rules.vdg`, the three sheets and any log with its mapping to `check_intake`. Set `at` to the end of the period checked.
2. Compare `basis.checker` and `basis.intake` with the pins. If either differs, follow "Versions" in SKILL.md.
3. Read the answer as below.
4. Call `check_intake` with `each: true`. For each rule of `procedure.md` on the order of acts, such as "the absence is recorded before the deputy approves", read `failedDuring`: a policy that failed during the period and passes at the time of judgment is a departure from such a rule, although the verdict does not include it. Report it with the records at which the failure began and ended.
5. Where one rule could be broken by more than one decision of the period, check one decision at a time: a policy over the whole class fails once in a history, however many decisions depart from it (finding B3).

| Field of the answer | What it means for the record |
|---|---|
| `verdict` | `departures`, `undetermined` or `no-departures`, under the rules file, for the rows sent |
| `departures` | Departures under every reading of the rows |
| `restingDepartures` | Departures under some readings only, with `restsOn`, the rows they rest on |
| `recordedActsRefused` | Acts the rows show and the interpreter refuses. Either a record is missing or the act was done without what the rules require; the check cannot tell which |
| `unconverted` | Log rows the mapping could not convert. The verdict cannot be `no-departures` while any remains |
| `times.assigned` | Rows whose time was assigned by their order in the sheet. A rule on order between such rows rests on that order |
| `coverage` | The sources examined; the check holds only for them |
| `failedDuring` | With `each: true`: policies that failed during the period and pass at the time of judgment, with the records at which the failure began and ended |
| `mandates` | Acts of a body read as acts under a mandate given to the representative for that act alone. Report them as a reading of the records |
| `problems` | Rows the intake refused to read. Correct them before anything else |

On entry, a refused row or a problem usually means an entry error, such as an approval entered before the grant of authority it needs. Look at the source again before you report it. If the row is as the source shows, it is a finding, not an error, and it is reported.

At the first check, a refused recorded act or a departure that rests on a missing row usually means a record the procedure needs is not being kept, or not yet filed. Report it as a finding about the recording.

## What is reported

Report as [departures-report.md](departures-report.md) says: one item for each finding, with its rule, decision, rows, readings, times and any exception that covers it, and a status. Do not state whether a departure is a fault in practice, a fault in the rule or an accepted exception; the owner of the procedure answers, and you record the answer in the item. A check that finds nothing is recorded in the log and reported only at the intervals the plan sets.
