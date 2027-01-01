# One engagement as a Claude project

Programme proposal 0005 (Part D) gives each engagement its own Claude project: one project for one class of decisions of one client. The project holds the engagement's files, and its instructions tell every conversation in it to work under this skill. This file says how the project is set up, which files it holds and under which names, and how a conversation in it starts and ends. Roadmap item RM-ADV-07.

The project belongs to the client and lives in the client's Claude account. Nothing in it is sent to the programme.

## Setting up the project

Tell the client, or the answerable person, to do the following once. The names of menus in Claude change; describe what is to be done and let the client find it.

1. **Skills.** Install the governance advisor skill in the account, from the packaged file `governance-advisor.zip`. A skill installed in the account is available in every project of the account. When the change is to be recorded after the date in force, also install the governance recorder skill, from `governance-recorder.zip`; it keeps the record of step 8 and runs its checks.
2. **Connector.** Add the Decision Governance connector as a custom connector, at `https://decisiongovernance.ivanjureta.com/mcp`. It needs no sign-in. [connector.md](connector.md) lists its tools.
3. **Project.** Create a project named after the class of decisions, such as "Capital requests: governance advice". Do not use a person's name in it.
4. **Instructions.** Paste the project instructions from [../templates/project-instructions.md](../templates/project-instructions.md) into the project's instructions, with the placeholders filled. You may fill them at step 1 and give the client the text.
5. **Access.** Share the project only with the people the client decision owner names. Record who has access in the engagement note.
6. **Files.** Add the client's material under the names below as it is released.

Where the client cannot use projects, the engagement can be run in single conversations. Each conversation then starts from `advice-record.json` and the files of the steps to come, which the client attaches.

## Files and names

A project's files have no folders, so names carry the kind of file. Use these names. A client that keeps the engagement in a document store may use the paths shown instead. The hypothetical test engagement of the advisor repository uses the paths.

| Name in the project | Path in a document store | What it is | Written by | At |
|---|---|---|---|---|
| `advice-record.json` | `advice-record.json` | The advice record | Advisor | Every step |
| `procedure.md` | `procedure.md` | The procedure, as a recommendation | Advisor | 7, or 6 |
| `rules.vdg` | `rules.vdg` | The rules file of the advice | Advisor | 3, amended at 7 |
| `rules-current.vdg` | `rules-current.vdg` | The rules in force before the change | Advisor | 7 |
| `rules-second.vdg` | `rules-second.vdg` | The second rules file of the rule-writing loop | Second modeller | 3 |
| `second-modeller-brief.md` | `second-modeller-brief.md` | The brief given to the second modeller | Advisor | 3 |
| `T1.json`, `T2.json` | `tests/T1.json` | Test histories | Advisor | 3, 7 |
| `S1.json`, `S2.json`, or as the second modeller names them | `tests/second/S1.json` | Test histories of the second modeller, if any | Second modeller | 3 |
| `source-D1-<short name>.<ext>` | `sources/D1-<short name>.<ext>` | Documents of the client, numbered D1, D2 | Client | 1 to 3 |
| `source-I-notes.md` | `sources/I-notes.md` | Interview answers, numbered I1, I2, by role | Advisor, confirmed by the client | 1 to 3 |
| `records-about.csv`, `records-actors.csv`, `records-acts.csv` | `records/about.csv`, `records/actors.csv`, `records/acts.csv` | Records of past decisions in the intake format | Advisor, from the client's records | 5 |
| `records-<log>.csv` and its mapping | `records/<log>.csv`, `records/<log>.mapping.json` | A log with its mapping, where the intake uses one | Client | 5 |
| `recording-about.csv`, `recording-actors.csv`, `recording-acts.csv` | `recording/about.csv`, `recording/actors.csv`, `recording/acts.csv` | Acts recorded after the date in force, in the intake format | Recorder, from the client's records | After 8 |
| `recording-<log>.csv` and its mapping | `recording/<log>.csv`, `recording/<log>.mapping.json` | A log of a source system with its mapping, for the recording | Client | After 8 |
| `recording-log.json` | `recording-log.json` | The recording plan, entries, corrections, checks, exceptions and reports | Recorder | After 8 |
| `report-P1.md`, `report-P2.md` | `reports/P1.md` | Departures reports to the owner of the procedure | Recorder | After 8 |
| `evaluation.md` | `evaluation.md` | The evaluation report | Advisor | 9 |
| `review-about.csv`, `review-actors.csv`, `review-acts.csv` | `review/about.csv`, `review/actors.csv`, `review/acts.csv` | Records of the review period in the intake format | Advisor, from the client's records | 9 |

The source files are client material and stay in the project. The rules for what is sent out are in [SKILL.md](../SKILL.md), under "Client material".

## A conversation in the project

Each conversation does one step or part of one, so that the record can be confirmed and saved before the next.

**At the start.**

1. Read `advice-record.json` if the project holds it. Check it against the schema. Tell the client which steps are confirmed and which is next.
2. Check the connector and the versions, as [SKILL.md](../SKILL.md) says under "Before you start".
3. Name the files of the project you will read in this step. Do not read client material that the step does not need.

**At the end.**

1. Update `advice-record.json`: the step's state, what was confirmed, by whom and when.
2. Give the client every file you wrote or changed, under its name in the table above.
3. Ask the client to replace the files of the project with them. Where Claude can save to the project itself, save them and say which you saved. Otherwise the client adds them; the next conversation reads only what the project holds.
4. Say which step comes next and what the client needs to bring to it.

A conversation that ends before a step is confirmed leaves the step `in-progress` in the record, with what remains.

## The second rules file

The second modeller must not see `rules.vdg`. A conversation inside the project sees the project's files, so the second rules file is not written there. [rule-writing-loop.md](rule-writing-loop.md) gives the means: a separate agent, or a conversation outside the project with only the brief and the material it lists. The file it returns is added to the project as `rules-second.vdg`.

## Closing the engagement

When the client has decided on the advice, or at step 9 when it has decided on the evaluation:

1. Set the remaining steps of `advice-record.json` to their final state, `confirmed` or `skipped` with the reason.
2. Give the client the final files.
3. Tell the client that the project may be kept for the review at step 9, and that the files are the client's to keep or delete. The programme holds no copy.

## Limits

- The template has been checked by laying out the files of a hypothetical test engagement under these names. It has not yet been used in a client's Claude account.
- Claude's handling of project files, such as whether it can write to them and how much of them a conversation reads, depends on the client's plan and on changes to Claude that the advisor does not control. The advice record, not the conversation history, is the record of the engagement.
