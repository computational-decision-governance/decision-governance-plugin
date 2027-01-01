# Writing and checking `rules.vdg`

The rules file states the client's rules in VDG-SL, so that the `check` tool can test histories of acts against them. This file says how the advisor writes it, how it writes test histories, and how it reads the answer of `check`. The language itself is defined in VDG Draft 4, which you read through the connector. This file does not restate it.

## What to read

| You need | Read with `read_page` |
|---|---|
| The text syntax `vdg-text@0.3-candidate`: documents, genesis, commands, rule sets, policies | `/specification/s-9/` |
| The relations a rule reads and their columns, such as `selection`, `approval`, `authority` and `effective` | `/specification/s-4/` |
| The relations readable by rules, and how recorded values are exposed | `/specification/7b/` |
| Commands and their arguments | `/specification/s-5/` |
| Formulas, rules and queries | `/specification/s-7/` |
| Norm records: obligations, prohibitions, permissions | `/specification/s-8/` and the pages of §6A |
| Who may decide, approve, commit and lock | the pages of §6 |
| The default lifecycle of a decision: options, selection, approval, commitment | `/specification/m-5/` |
| Histories and the genesis | `/specification/m-2/` |
| AI agents as actors, mandates and provenance | `/specification/proposals/0104/` |
| The rule templates for common procedures | `/specification/templates/`, then the page of the template |
| The history intake format: sheets, short acts, readings, the answer of the intake check | `/specification/intake/`; the design choices and rulings in `/specification/proposals/0107/` |

Start from `/specification/` for the list of pages. Record the revision shown at the top of each page you use.

S.9 describes `vdg-text@0.3-candidate` as unexecuted because the interpreter does not parse it. The checker behind the `check` tool does parse it, from checker version 0.1.0. Write rules files in it.

## Starting from a rule template

The site publishes five rule templates for common procedures (version 0.1, pinned in `pins.json`): approval before commitment, approval limits, procurement quotes, committee vote, and a duty to act by a deadline. Where a rule of the client has the form of one of them, start from it.

1. Read the template's page. It states the procedure in plain language, its parameters, what it records and checks, the choices of reading it fixes, and what it does not express.
2. Compare the client's rule with the plain-language procedure. Where they differ, write the rule from the specification instead, or record the difference as a reading.
3. Present each choice of reading that the template fixes to the client as a reading C1, C2 and so on. The client chooses; a template's choice is not the client's.
4. Call `fill_template` with the template, its parameters in the client's terms (actors by role), one entry in `decisions` for each decision of a test case, the engagement's genesis, and the acts of the case as an attempt script. The answer holds the rules file and the history.
5. Add the advisor's comment block to the rules file, and record in `rules[].vdg` which of the template's policies and norms states each plain-language rule. Keep the template's policy names, so that its tests still apply.
6. Record the template and its version in the advice record, as [connector.md](connector.md) shows.

Do not reproduce a template from memory, and do not fill one by hand: `fill_template` checks the parameters and refuses a missing or undeclared one. Where no template fits, write the rule from the specification.

## Rules in plain language first

Write each rule as one sentence the client's staff would recognize, numbered R1, R2 and so on. For each rule record:

- the source passage it comes from;
- the CDG identifier it rests on, such as delegated authority (DGP-013) or rule (DGC-0123);
- how it is stated in `rules.vdg`: as a grant of authority in the history, as a norm issued in the history, as a check or requirement of the rules file, or as not expressible, with the reason.

The client confirms the plain-language text. The client does not confirm the code.

## Where each part of a rule goes

In Draft 4 some parts of a procedure are acts recorded in the history, and others are checks in the rules file. The checker reads the two separately.

| Part of the procedure | Goes in | Why |
|---|---|---|
| Who decides and who approves a decision | The history: grants of authority (`grant-authority`) | Authority is conferred by an act at a time |
| Bodies, members and their voting rule | The history | Created and changed by acts |
| Obligations, prohibitions and permissions | The history: a norm issued by an actor with the authority to issue it (`issue-norm`) | A norm comes into force through an act |
| Conditions that every decision of the class must meet, judged on the record | The rules file: a rule set and its policies (`check`, `require`) | Judged on the state of the record at a time |

The rules file holds at most one rule set and any number of policies. It holds no commands, genesis or entries. The setup acts that every history of the client needs, such as grants of authority and norms, are kept in a section of `procedure.md` headed "Setup acts", in the text syntax, so that each test history starts from them.

## Conventions of the advisor

- The first line is `vdg text "vdg-text@0.3-candidate";`.
- A comment block after it names the engagement, the class of decisions, the date, the pinned VDG revision and the status: "Recommendation. Not in force until adopted by the client decision owner."
- Each policy name begins with the plain-language rule it states, such as `R3-order-after-approval`. A rule stated by several policies uses one prefix for all of them.
- A comment above each policy gives the plain-language text of the rule.
- Actors are named by role, never by personal name.
- The decisions of the class are marked with one class word, recorded by `assert(predicate: tag, tuple: [decision, word])` when each decision opens, so that one rules file covers every decision of the class.
- Amounts are integers in the currency's whole units. Deadlines are instants. Date arithmetic and computed amounts are not written; where a rule needs them, record it as not expressible and say why.

## Test histories

A test history is a small hypothetical sequence of acts for one case, such as "a request of 600,000 approved by the chief financial officer and then ordered". Write it as JSON, the form that `check` takes:

```json
{"genesis": {...}, "attempts": [{"at": "2027-01-11T09:00:00Z", "actor": "cfo", "op": "approve", "args": {"selection": "s-1", "value": "yes"}}]}
```

The genesis follows the grammar of S.9: aggregate, record time, profiles, actors with their kind, role and principal, administrators and timekeeper. Use the same genesis for every test of an engagement. Each history starts with the setup acts, then the acts of the case.

For each case:

1. Describe the case to the client in one sentence.
2. Ask the client for the expected result: allowed or not allowed, and under which rule.
3. Record the prediction with its date before you call `check`.
4. Call `check` with `rules.vdg` and the history.
5. Compare the verdict with the prediction and record whether they agree.

Where the rules come from a template, `fill_template` writes the history: the setup acts, the acts of each decision, then the acts of the case. Its tests on the template's page are examples of cases.

Write at least one case that the rules should admit and one that they should refuse for each rule. At step 7, add a case that removes one part of the adopted arrangement and shows the stated property fail.

## Histories from the client's records

At step 5 the acts come from the client's records. Enter them as rows of the intake format (`/specification/intake/`): the sheets about, actors and acts, with the source of each row, who made the record and who entered it. Records kept in another system, such as a purchase order log, can be sent as the log with a mapping, which converts its rows and lists each row it could not convert. Send the intake and `rules.vdg` to `check_intake`. It builds and checks one history for each combination of readings of the missing and ambiguous records, at most 64. Resolve records with the client before marking more than a few as missing or ambiguous.

A policy written over the whole class, such as `not rule ext.wrongApprover(capital)`, fails once in a history, however many decisions depart from the rule. A second departure from the same rule is not reported, and the timeline shows only the first change. Where more than one decision of the records could depart from the same rule, check one history per decision, or write the policy once for each decision named in the records.

A record that should exist and was not found is entered as missing: it has the readings "took place" and "did not take place". A record that can be read in more than one way is entered once for each reading.

Three points of the intake format at version 0.2.0 (format `vdg-intake/0.2`):

- A reading whose act is `none` says that the act did not take place. It leaves date, time, actor, representative and arguments empty; the intake check refuses the row otherwise.
- A body, such as a board, is entered as an actor of kind `body`. Each of its acts names, in the column `representative`, the person or AI agent who acted for it, such as the chair who signed the minute. The intake check reads the act as one under a mandate for that act alone and lists it under `mandates`. Report that the act rests on this reading; whether the representative was entitled to act for the body is a question for the rules file or the client.
- For a rule on the order of acts, call `check_intake` with `each: true`. Its answer lists in `failedDuring` each policy that failed during the period although it passes at the time of judgment, with the records at which the failure began and ended. Report such a failure as a departure for each rule that `procedure.md` says is read from the timeline. The verdict of `check_intake` does not include it.

## Reading the answer of `check_intake`

| Field | What you do with it |
|---|---|
| `verdict` | `departures` if a departure holds under every reading; `undetermined` if a departure holds under some readings only, if a recorded act is refused, if the checker leaves anything undetermined or if a log row was not converted; otherwise `no-departures`. Report it with the coverage, never alone |
| `departures` | Departures under every reading. Report each with its rule and its acts |
| `restingDepartures` | Departures under some readings, with `restsOn`, the records they rest on. Report each as resting on those records, and ask the client whether the records can be found |
| `recordedActsRefused` | Acts that the records show and that the interpreter refuses, with their records and `restsOn`. Either a record is missing or the act was done without what the rules require; the check cannot tell which. Report each as a refused recorded act |
| `unconverted` | Log rows that were not converted. Correct the mapping or enter the rows by hand |
| `coverage` | The sources examined and the statement that only marked gaps are tested. Repeat both whenever you report the verdict |
| `byReading` | The checker's verdict under each combination. Use it to explain a result that rests on a record |
| `failedDuring`, `timeline` | With `each: true`: the policies that failed during the period and pass at the time of judgment, and every change of status with its record. Read them for each rule on the order of acts, as above |
| `mandates` | The acts of a body read as acts under a mandate given to the representative for that act alone. Record each in `limits` of the advice record as a reading of the records |
| `basis` | The intake and checker versions. Record them in `checks` |

The verdict of `check_intake` already applies the owner's ruling on question 2 of VDG proposal 0107. Record it in `checks` as it is.

## Reading the answer of `check`

| Field | What you do with it |
|---|---|
| `verdict` | `no-departures`, `departures` or `undetermined`. Report it with the case, never alone |
| `departures` | Each failed policy and each violated norm, with the checker's reason. Report each with the plain-language rule it states |
| `undetermined` | What the checker could not decide. Follow [undeterminable-answers.md](undeterminable-answers.md); never count it as compliance or departure |
| `notes` | Attempts the interpreter refused. A refused attempt took no effect, so it is not a departure. In a history built from records it is an act the records show; report it as resting on a missing record or as an act done outside the rules, and let the client decide |
| `rules.advisories` | Remarks that never change a result. `NO_VALUE_RECORDED` for an option that was not selected, such as "Do not proceed", needs no action. For a selected option it means that a rule could not see a value; check that the history records it |
| `timeline` | With `each: true`, the acts at which each policy changed status. Use it at step 5 to find the act behind a departure. A policy is judged on the record at the time of judgment, so a rule on the order of acts, such as "the absence is recorded before the deputy approves", passes once the later act is on record. For such a rule, call `check` with `each: true`, or `check_intake` with `each: true` for histories built from records, and report a departure where the timeline shows the policy failing at an act, even if it passes at the end |
| `checker`, `basis`, `inputs` | The checker version, the versions it rests on, and the digest of the rules. Record them in `checks` of the advice record |

A verdict holds under the rules file given. It does not say whether the rules file states the client's procedure. Say so whenever you report a verdict.

Use `check_intake`, not `check`, for histories built from records. `check_intake` with `each: true` gives the timeline of every reading. If `check` is used on such a history, a refused act in `notes` makes the result `undetermined`, whatever the verdict of `check` (owner's ruling on question 2 of VDG proposal 0107). Record it in `departures` with the refused act as `refused-recorded-act`.

## When `check` refuses the input

An answer with `status: invalid` lists `problems`. Correct the rules file or the history and check again. Do not report a verdict for an input the checker refused. If a rule cannot be written so that the checker accepts it, record it as not expressible, with the problem.
