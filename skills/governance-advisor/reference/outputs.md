# The output files

The advice ends with three files that the client keeps where it keeps its own records. They are client material. None of them is placed in a repository of the programme.

| File | For whom | Format |
|---|---|---|
| `procedure.md` | The people who apply the procedure, and the client decision owner who adopts it | Markdown, from [../templates/procedure.md](../templates/procedure.md) |
| `rules.vdg` | The `check` tool, and anyone who checks histories against the procedure later | VDG-SL text, `vdg-text@0.3-candidate`, as in [rules-file.md](rules-file.md) |
| `advice-record.json` | A later session of the advisor, and anyone who reviews the advice | JSON, format `advisor-advice-record/0.1`, valid against [../schemas/advice-record.schema.json](../schemas/advice-record.schema.json) |

The test histories are kept with them, one JSON file per test, named after the test identifier (`T1.json`, `T2.json`). They are needed to run the tests again. The rule-writing loop adds `rules-second.vdg`, the second modeller's rules file, and `second-modeller-brief.md`, the brief it was given. Step 9 adds `evaluation.md`, from [../templates/evaluation.md](../templates/evaluation.md). [engagement-project.md](engagement-project.md) gives the name of each file in the client's Claude project.

When step 7 amends the rules, the rules in force are kept as `rules-current.vdg`, unchanged. The tests of step 3 and the histories of step 5 were checked under them, and can only be checked again under them. Each test and each check in the advice record names its rules file (`rules_file`).

## `advice-record.json`

The advice record is written at step 1 and updated at the end of every step. It records what was found, what was recommended and why, and what the client confirmed and chose. Every finding, rule and option cites an identifier with its version.

Its main parts:

| Part | Written at | Holds |
|---|---|---|
| `engagement` | 1 | Class of decisions, request, decision owner, answerable person, advisor, reviewer, permission, material |
| `versions` | 1 | `pins.json` as packaged, the versions read, and any difference told to the client |
| `steps` | each step | The state of each step and who confirmed it |
| `objectives`, `constraints` | 1 | The objectives form |
| `sources` | 1 to 5 | References to the client's documents, interviews and records, not their content |
| `process` | 2 | The process description, statement by statement |
| `rules`, `readings` | 3, 7 | Plain-language rules, how each is stated in `rules.vdg`, the readings chosen and not chosen |
| `readback` | 3, 7 | Each policy, norm and grant of authority written back in plain language from the rules file, with the rule it states, the difference found and the client's confirmation |
| `second_rules_file` | 3 | Who wrote the second rules file, by which means and from what; the comparison of verdicts on the same histories; each difference, its kind and how it was resolved |
| `findings` | 4 | The assessment register |
| `departures` | 5 | Departures, refused recorded acts and undetermined results, with the records they rest on |
| `open_questions` | any | Answers that could not be determined, with the actions taken |
| `options`, `recommendation`, `choice` | 6 | The options table, the advisor's preference, the client's choice |
| `property`, `tests`, `checks` | 3, 7 | The property of the change, the test cases with predictions and verdicts, each call of `check` and `check_intake` |
| `records_and_review` | 7, 8 | What is kept from the first day, by whom, and when the change is reviewed |
| `implementation` | 8 | Adoption, changes, date in force, transition, records, who records, exceptions, people informed, first check |
| `evaluation_plan` | 8 | Questions, baseline, decision-quality measures, outcome-quality measures, intended outcomes recorded, who evaluates, decision rule, what the evidence can show; confirmed before the date in force |
| `evaluation` | 9 | The period, the records examined, conformity, each decision's decision quality and outcome quality, the comparison with the baseline and the client's decision |
| `limits` | 1, updated | The limits stated to the client |

Keep personal names out of the record where a role serves. The record holds references to sources, not their text.

The `status` of the record is always `recommendation`. The `hypothetical` flag is true for an exercise that uses no client's material.

## `rules.vdg`

The rules file holds one rule set and its policies. The acts that set up authority, bodies and norms are part of each history; `procedure.md` lists them under "Setup acts". [rules-file.md](rules-file.md) gives the conventions.

## `procedure.md`

The procedure is written for the people who will apply it. Its status section states that it is a recommendation until the client decision owner adopts it, names the answerable person for the advice, and gives the component versions used.

Write it in plain language, in the client's terms. Cite CDG identifiers where a rule or reason rests on them, with a short name the first time. Mark hypothetical examples as such. Follow the section order of the template; leave out a section only where the template says it may be left out.

## Offering the files

At the end of each step, offer the client the current `advice-record.json`. At the end of step 8, or of step 6 when no option is adopted, offer all the files and the test histories. At step 9, offer `evaluation.md` and the updated record. If the client has a document store or a database connected to Claude, offer to save the files there instead.
