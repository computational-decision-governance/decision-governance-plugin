# How acts are recorded

This file says what the recording plan holds, how each act becomes a row of the intake, how a row is attributed and marked with its provenance, and how rows are corrected. Roadmap item RM-ADV-05. The intake format is VDG's history intake, format `vdg-intake/0.2` (version 0.2.0); read its page with `read_page` at `/specification/intake/` before the first entry, and record the revision shown at its top.

Terms, cited with concepts release 1.2.0: decision record (DGC-0035), provenance (DGC-0235), AI agent (DGC-0225), principal (DGC-0226), mandate (DGC-0227), compliance (DGC-0134) and evidence of compliance (DGC-0135).

## The recording plan

The plan comes from `implementation` in the advice record, written at step 8 of the advisor. It is confirmed by the owner of the procedure before the first entry and kept in `plan` of `recording-log.json`.

| Part | What it states | Taken from |
|---|---|---|
| Procedure | `procedure.md`, `rules.vdg` and the digest of each, the date in force and the transition | Advice record: `files`, `implementation.in_force`, `implementation.transition` |
| Owner of the procedure | The person or body, by role, who receives the reports and decides what a departure is | Ask; the client decision owner of the engagement unless the client names another |
| Keeper of the record | The 1 person who keeps the Claude project up to date with the documents, the intake sheets and the log, and where the copy is kept | Ask |
| Records | For each rule: the record that shows the act, its source, who makes it, and how it reaches the intake (below) | `implementation.records`, `implementation.who_records` |
| Actors | Each role that acts, with its kind: person, body, system or AI agent; for an AI agent, the person or body it answers to | `procedure.md`, setup acts; ask about AI agents in use |
| Setup acts | The acts every history needs, such as attribute definitions and grants of authority | `procedure.md`, section "Setup acts" |
| Exceptions | How an exception to a rule is approved and recorded | `implementation.exceptions` |
| Checks | When each check of [checks.md](checks.md) runs, and who may ask for a check before an act | `implementation.first_check`, the review date; ask for the interval of periodic checks |

Where the advice record does not state a part, ask the owner of the procedure. Do not assume it.

## How an act reaches the record

There are four routes. Each gives a different degree of independence between the act, its record and the row.

| Route | Example (hypothetical) | `source` | `source_author` | `entered_by` |
|---|---|---|---|---|
| A. Read from a source system through a log and its mapping | Purchase orders exported from the purchasing system | The system and line, from the mapping's template | The system | `read from the log by the mapping` |
| B. Entered from a document the actor made | The signed request form; a board minute | The document and item | The role that made the document | Your role, such as `recorder` |
| C. Reported in the conversation by the person who acted | The sponsor says the business case was submitted today | `report in conversation, <date>, by <role>` | That role | Your role |
| D. Reported in the conversation by someone else | The sponsor says the chief financial officer signed yesterday | `report in conversation, <date>, by <role>; <document> not seen` | The role that reported it | Your role |

Prefer the routes in the order A, B, C, D. The plan names a route for each record. When an act reaches you by a later route than the plan names, enter it, say so in `source`, and ask for the record of the planned route. An act reported by route D is entered as `missing` until a record of route A or B is found, because the report is not a record of the act: its row describes the act as it would have been, with the date given.

A log is better read than copied. When the client can export a log from its system, ask for the log and keep its mapping in the record, so that the rows come from the system and not from you. The mapping may set `source_author` and `entered_by` as fixed values.

## One row for each act

Fill the acts sheet as the intake page says. In addition:

- **`record`.** A stable identifier: the client's own reference where one exists, such as the request number and a sequence (`CR-201-13`) or the order number (`PO-4471`). Never reuse an identifier.
- **`date` and `time`.** The date and time of the act as the source gives it, not the time you enter the row. Give the time whenever the source has it. A rule on the order of acts, such as "the absence is recorded before the deputy approves", can only be checked between acts whose order is known; the intake otherwise orders acts of one date by their place in the sheet and lists them under `times.assigned`.
- **`actor`.** The role that performed the act, from the actors sheet. Not the role that recorded it.
- **`act` and its columns.** A short act of the intake, or a command of the VDG registry with `args`. Use the setup acts of `procedure.md` for the attributes and grants, so that the rows match the test histories of the engagement.
- **`source`.** A short reference, such as `signed request form CR-201` or `board minute 2027/31`. Do not copy the content of the document.
- **`source_author` and `entered_by`.** As in the table of routes.
- **`note`.** Free text for the client. It is not sent to a check.

Enter the rows of one decision in the order of the acts. Enter the setup acts once, at the start of the period.

## Attribution

The row's `actor` is the role that performed the act. Three cases need care.

1. **An act through an AI agent under a mandate.** The act is the represented person's or body's (owner's ruling of 2026-12-08; VDG proposal 0104, ruling 2). An AI agent that approves or orders in its own name is refused by the interpreter with `PRINCIPAL_REQUIRED`. The column `representative` of the acts sheet is for acts of a body only, so for a person enter the represented role as `actor` and name the AI agent and its mandate in `note` and in the log entry. Do not enter the AI agent as the actor of a commitment or approval.
2. **An act by a body.** A board or committee acts through a representative under a mandate (VDG proposal 0081). Enter the body in the actors sheet with kind `body`, and the person or AI agent who acted for it, such as the chair who signed the minute, as an actor of its own. Each act of the body names that actor in `representative`; without it the act is refused (`REPRESENTATION_REQUIRED`). The intake reads the act as one under a mandate for that act alone and lists it under `mandates`. Acts by motion (`open-motion`, `vote`, `close-motion`) are entered as rows of the members and need no representative.
3. **An AI agent acting in its own name.** An AI agent may create content, such as a draft, in its own name. Enter it in the actors sheet with kind `ai-agent` and `answerable`, the person or body it answers to. Its content carries a provenance (below).

You are an AI agent too. You are not an actor of the procedure: you appear in `entered_by` and in the log, not in the actors sheet, unless the procedure gives you an act of your own.

## Provenance

Content produced by an AI agent is recorded with its provenance (DGC-0235): which system produced it, its version, and the items of the record it was produced from. VDG requires it for content created by an actor of kind `ai-agent` and refuses the act otherwise (`PROVENANCE_REQUIRED`, VDG proposal 0104, ruling 4).

Enter it in `args` of the row that creates the content:

```json
{"provenance": {"system": "drafting assistant", "version": "1.0", "inputs": ["cr-202", "cr-202-go"]}}
```

- `system` and `version` are what the client or the system reports. Ask for them; do not guess.
- `inputs` are identifiers of items already in the record, such as the decision and the option the draft is about. An input that is not in the record is refused (`UNKNOWN_REFERENCE`).
- `configuration`, optional, is a digest of the system's configuration where the client keeps one.

A provenance record states what was reported. It does not show that the system named produced the content, nor whether a person reviewed it. When a person reviewed and adopted the content, record that as their own act, such as a selection or an approval.

Content a person produced with help from an AI agent, but submitted in their own name, is the person's act. The provenance may still be given, and it is kept; ask the person whether they want it recorded.

## Missing and ambiguous records

- **Missing.** No record was found of an act that the procedure requires or that another record implies, such as the approval before an order in the log. Enter the row as the act would have been, with `status` `missing` and the date the other records imply. Say in `source` what was searched.
- **Ambiguous.** A record exists and can be read in more than one way. Enter one row for each reading, with the same `record` and a `reading` label. A reading whose act is `none` says that the act did not take place; such a row leaves `date`, `time`, `actor`, `representative`, `args` and the argument columns empty, and the intake refuses it otherwise.
- **Resolving.** When the record is found or the reading settled, change the row through a correction (below). Ask the person who made the record, not the person whose act it is, where they differ.

Mark only what is unknown. Each mark doubles the number of readings a check builds, up to 64.

## Corrections

A row is never changed or removed without an entry in `entries` of the log, with `kind` `correction`: the record, the row before, the row after, the reason, who asked and when. A row entered in error is removed the same way. The sheet holds the rows as they now stand; the log holds how they came to be so.

A correction does not change the result of a check already run. The log keeps that result with the rows it was run on.

## Exceptions

An exception to a rule is approved as the procedure states and entered as an act of its own: the approver's act, with its source, in the rows of the decision concerned, and in `exceptions` of the log. [departures-report.md](departures-report.md) says how it is entered and how it is matched to the departure it covers.

## File names

In the Claude project, whose files have no folders, use the names in the second column. For the copy in a document store, use the paths in the first.

| Path | Name in a Claude project | What it is |
|---|---|---|
| `recording/about.csv` | `recording-about.csv` | About sheet: organization, subject, period, sources examined |
| `recording/actors.csv` | `recording-actors.csv` | Actors sheet, by role |
| `recording/acts.csv` | `recording-acts.csv` | Acts sheet |
| `recording/<log>.csv`, `recording/<log>.mapping.json` | `recording-<log>.csv`, `recording-<log>.mapping.json` | Log and mapping |
| `recording-log.json` | `recording-log.json` | Plan, entries, corrections, checks, exceptions and reports |
| `reports/<id>.md` | `report-<id>.md` | A departures report to the owner of the procedure |

Set `from` in the about sheet to the date in force, and `until` to the end of the period of the next check. Extend `until` as the period runs.
