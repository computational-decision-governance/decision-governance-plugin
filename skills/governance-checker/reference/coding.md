# From the reading to a check

Read `/specification/intake/` through the connector's `read_page` if anything about the row format is unclear.

## The facts the rules read

Open `rules.vdg` and the setup records and list what they read: tags such as `legal-reviewed`, attributes such as `yearly-price`, selections and approvals. Those names are the only thing the check sees. For each, find the act in your reading that sets it. List two kinds of gap for the report:

- a fact the rules read that no evidence sets;
- a finding of your reading that no rule reads, such as silence, a missed deadline or a confirmation given before the matter changed.

**Take every identifier from the rules and the setup records, never from the example below.** A rule that names `head-of-legal` cannot fail for an actor you called `legal`: it passes without a warning. The same holds for a role that a person fills in this decision, such as the proposer: if the rules compare people, use the identifier of the person's own position. The administrator is the actor to whom the setup records grant `regulates`, or the one who issues them. The text of an option has to match the rule letter by letter.

## The setup records

The setup records hold attribute definitions, standing grants of authority and norms. Some rules of the procedure may exist only there, as norms. Without them those rules are not tested, and nothing in the checker's answer says so.

| What the user has | What you do |
|---|---|
| `setup.json`, a list of intake rows | Use its rows as they are |
| A test history of the engagement, such as `tests/T1.json` of the governance advisor | Take the acts before the first decision opens, and turn each into a row as [rows.md](rows.md) says |
| The section "Setup acts" of `procedure.md`, in the text syntax | Write each act as an intake row in a `setup.json`: `act` is the command, `args` its arguments |
| A setup record that another file mentions, or a rule that no check and no norm tests | Ask for the setup records. If they cannot be had, run the check without them, name the untested rules on the first page, and judge them by reading |
| None, and every rule of the procedure has a check in `rules.vdg` | Run the check, and say in the basis that no setup records were given |

In the last two cases, write the attribute definitions that the rules need, because an attribute cannot be entered without one, and say so in the basis. One definition looks like this:

```json
{"act": "define-attribute", "args": {"id": "yearly-price", "fields": {"label": "Yearly price", "domain": {"kind": "integer", "unit": [["EUR", 1]]}, "purpose": "descriptive", "scope": "node"}}}
```

Do not write a missing norm yourself and report its result as the checker's. A norm is part of the agreed procedure.

Setup rows take the date of `from` in the about sheet. Set `from` before the first message and at least one day before the `from` date of the earliest norm, because the interpreter refuses a norm that begins before it is recorded. List the norms you found, and compare that list with the procedure.

## Write the rows

There are 2 ways to write the rows. They give the same intake.

- **With the script.** The copy of this skill from the website has a folder `scripts`. If it's there and you can run Python, read `README.md` in that folder. The script writes the rows and refuses common errors.
- **By hand.** The plugin has no script. Follow [rows.md](rows.md), which gives the form of each row, a complete example and the checks to make before you send anything.

The rules below hold both ways.

- One message may hold several acts. Each act gets its own row or rows.
- An ambiguous act gets two readings: it took place (A), or `none` (B). For other readings, see the intake page.
- An uncertain record holds one uncertain act. If a message holds two, give each its own record, such as `M4-view` and `M4-objection`, and leave out one that no rule reads.
- Several messages may point to the same missing act. Enter that act once, as one `missing` record that names them all as its source.
- The whole minimum for one decision is: open it, tag its class, grant who decides and who approves, add two options, then select, approve and commit. Grants for a decision go after it is opened, so not in the setup records. Whoever commits, such as the person who signs or orders, needs the `decides` authority as well as the proposer.
- **Grant `approves` only to the approver whose act is in question.** A commitment needs a yes from everyone who holds that authority when the selection is made. Where the procedure lets one of several people approve, grants to all of them would require all of them. If two of them may each have approved, check the one the evidence points to, and treat the other by reading and in the questions.
- If the proposal was sent before the file was opened, enter the opening first and the proposal just after it, and say so in the basis.
- A tag or an amount is entered with the keeper of the record as the actor, whoever sent the message. A selection, an approval and a commitment are entered with the person who did it.
- When a fact ends, such as a suspension, no later row withdraws it, or a rule about an earlier act would fail at the end of the period. Compare the end date with the acts yourself.
- An act that lacks a required element, such as a signature without a date, is entered without that element. Do not add a `missing` row for the element unless something suggests that it was recorded elsewhere, because that turns a certain finding into one that depends.
- Date a missing act where the messages imply it took place, and always before the act that depends on it. State the assumed date in the report's basis.
- A missing act that no rule reads goes in the report, not in the rows.
- Give an offset from UTC only if the evidence states or clearly implies a time zone. It matters only when it could change the order of acts.
- An act by a delegate is entered with the delegate's message as the source.
- A confirmation that is entered as a tag shows only that the keeper recorded it. The report names who confirmed.

Each uncertain record doubles the readings, up to 64. If there are more than six, leave out of the check those that no rule reads.

## Run it

Send the rules file without its comments, and the intake, to `check_intake`. Comments often name the organization. The tool takes both as text in the call, so a copying slip is possible: compare `counts.rows` and `counts.readings` in the answer with the numbers you expect, and look at `recordedActsRefused`. Set `each: true` if a rule on the order of acts is written as a check rather than a norm, and read `failedDuring` for it. Other entries there, such as a rule on a report that had not yet arrived, show only the normal wait and are not departures.

**Before a decision.** Rules about approval cannot fail while nothing is approved, so an empty result means little. Add a trial approval as the approver would give it if everything else were done properly: the approval, the amount now proposed, a reason if one is needed, and the commitment. Name these records `TRIAL-1` and so on, and say `trial` in `subject`. What still fails has to be settled first.

Use the approver the user names. If the procedure does not let that person approve, run a second trial with the person who may, because the user needs both answers: why not, and what is still open for the right approver. The report's result is the one for the approver the user named.

The trial sees only what the rules cover. A step that is still open, such as views that people may give until Friday, does not appear in it, although it may be the main reason to wait. Take open steps from your walk through the procedure and put them on the first page with the rest.

Never pass trial rows on as a record. Take them out of any intake that you save or hand over.

## Read the answer

| Field | Report as |
|---|---|
| `departures` | Broken under every reading |
| `restingDepartures` | Depends on the records in `restsOn` |
| `recordedActsRefused` | First look for an entry error. If the row is right, an earlier act is missing or the act was done without it |
| `problems` | Correct the rows and run again |
| `policies`, `norms` with `pass` or `fulfilled` | Kept, on the evidence supplied, unless the pass is empty (below) |

**Empty passes.** A rule also passes when the fact it compares is absent. "The price is within the limit" passes if no limit was recorded. For each pass, ask which rows it rests on. If there are none, report "cannot be determined" or "does not apply". Two cases are easy to miss:

- **A refused commitment.** When no approval is in the rows, the interpreter refuses the signature or order (`APPROVALS_REQUIRED`) before the rules file is read. A rule such as "signed only after approval" then passes, although it is the rule in question. If the commitment is in `recordedActsRefused` under any reading, report that rule from there: it depends on the records in `restsOn`, or it is broken on the evidence if no record suggests an approval.
- **A norm for someone who did nothing.** It is reported as `fulfilled`.

An empty `norms` list, or refused setup rows, means those rules were not tested at all.

**Presence is not content.** A tag shows that something was recorded, not that it was complete or current. Where the checker leaves a rule open and your reading goes further, keep the checker's result in the table and give your reading beside it, labelled as yours.

Compare the answer with your own reading of the rules before you report. If they differ, find out why: usually a row is wrong, and sometimes the rules file does not say what the procedure says. Report the second as a finding.

Save from the answer: `basis`, `verdict`, `counts`, `departures`, `restingDepartures`, `failedDuring`, `recordedActsRefused`, `undetermined`, and the status of each policy and norm.
