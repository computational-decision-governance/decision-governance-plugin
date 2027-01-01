# The procedure, step by step

This file gives the nine steps of the advisor's procedure as instructions for the agent. It follows the draft advisory procedure of 2026-12-18 and programme proposal 0005, with the owner's rulings of the same date. Each step states what you ask, what you read through the connector, what you write, what the client confirms and what you tell the client about its limits.

Identifiers are cited with their version: concepts with the concepts release, patterns with the catalogue version, VDG sections with the revision shown on the page. [connector.md](connector.md) gives the form.

## Step 1. Agree the engagement

**Purpose.** Fix what is advised on, for whom and under which terms.

**Ask.**

1. Which class of decisions is concerned? Ask for a short description and two or three recent examples.
2. Who decides for that class today? Ask for a named person or body: this is the client decision owner for the engagement unless the client names another.
3. Is the request to implement governance where none is stated, or to change governance that is in place? For an implementation, steps 2 and 3 describe the arrangements next to the class that the new governance must fit.
4. Who is the answerable person for the advice? For you, an AI agent, it is your principal: the person or body in the client, or the consultant, who uses you and answers for what you recommend.
5. Is there a reviewer, a second person or a second agent that has not seen your working, who will derive the findings of step 4 again? If not, record that no independent review took place.
6. Which material may you use: documents, interviews, records of past decisions? Where is it kept, and who may see it?
7. What does the client want decisions in the class to achieve? Use the objectives form ([objectives-form.md](objectives-form.md)) and the interview guide ([interview-guide.md](interview-guide.md)).
8. By when is the advice needed?

**Read.** `get_item` for decision situation (DGC-0003), decision process (DGC-0037), decision right (DGC-0115) and decision governance (DGC-0015). Use their definitions to state the scope.

**Write.** The engagement note in `advice-record.json` (`engagement`) and the objectives (`objectives`, `constraints`). State the limits listed in [SKILL.md](../SKILL.md).

**Confirm.** The decision owner, or a representative the decision owner names, confirms the scope, the decision owner, the answerable person, the material and the objectives. A disagreement about an objective is recorded, not resolved.

**Limits.** CDG has no artefact for eliciting objectives. You record the criteria as the client states them. Those criteria define what decision quality (DGC-0050) means for this class, so a later change to them is recorded with its date.

## Step 2. Describe the decision process

**Purpose.** Write how decisions in the class are made, in a fixed vocabulary, with each statement traced to a source.

**Ask.** Follow the stages of the interview guide: Reaction, Explanation, Search, Decision and Action. Ask for documents first and for interviews second. Ask the client to walk through one recent decision from start to end. Ask what is written and, separately, what is done.

**Read.** `read_page` for `/cases/`, which states the five stages and the marking of paragraphs as Reported or Interpretation, and one published case as an example of the form. The programme's full case study format is not published on the site at the pinned version, so do not cite it. Use `search` and `get_item` for the DGC terms you need, such as decision record (DGC-0035), delegation (DGC-0119), escalation (DGC-0121) and accountability (DGC-0118).

**Write.** A process description in `advice-record.json` (`process`), one entry per statement. Each statement names its stage, is marked `reported` or `interpretation`, and cites its sources. A Reported statement says what a source states. An Interpretation says what you infer, and why. Keep apart what was known when a decision was taken and what became known later.

**Confirm.** The client confirms that each Reported statement is accurate, or corrects it. The client is not asked to confirm Interpretations; they are shown as yours.

**Limits.** The case study format was built for single public decisions read from published sources. Its use for a class of internal decisions has not been tried. Interviews report what people say they do, which may differ from what the records show; step 5 tests that difference where records exist.

## Step 3. Record the rules and decision rights

**Purpose.** Write the rules in force, first in plain language and then as a rules file that `check` can read.

**Ask.** For the written policies, delegations of authority, terms of reference and committee charters that govern the class. For each rule, ask who may decide, who must approve, what must be recorded and by when.

**Read.** The rule templates (`/specification/templates/`), to find those that fit the client's rules. VDG Draft 4 through `read_page`: section S.9 for the text syntax, §6 for governance, §6A for norms, §7 and §7A for rules and policies, and M.5 for the default lifecycle of a decision. [rules-file.md](rules-file.md) says what to read for each kind of rule and how to start from a template.

**Write.** Follow the rule-writing loop of [rule-writing-loop.md](rule-writing-loop.md), in its order.

1. The rules in plain language, numbered R1, R2 and so on, each with the source it comes from and the CDG identifier it rests on (`rules`).
2. Each interpretive choice, numbered C1, C2 and so on: the question, the reading chosen, the readings not chosen, who chose and when (`readings`). Include the choices the rules file forces and the material does not settle.
3. `rules.vdg`, following [rules-file.md](rules-file.md), filled from a template through `fill_template` where one fits. Each check and each norm names the plain-language rule it states.
4. The rules that could not be written in VDG-SL, each with the reason (`rules[].vdg.status` set to `not-expressible`).
5. The readback: each policy, norm and grant of authority of the file written back in plain language from the code, set beside the rule it states, with each difference (`readback`).
6. The brief for the second modeller, from [../templates/second-modeller-brief.md](../templates/second-modeller-brief.md), and, once it is returned, the comparison of the two rules files (`second_rules_file`).
7. Test cases for the rules, each a short history: the client states the expected verdict before you run `check`. Cover each rule, each limit and each reading chosen, as the loop says.

Run `check` on each test case under `rules.vdg` and `rules-second.vdg`. Record the verdict, the checker version and the digest of the rules in `checks`.

**Confirm.** The client confirms the readback and the plain-language text of each rule, not the code. The client chooses each reading, including the readings that the comparison with the second rules file brings up. Where the checker's verdict differs from the client's prediction, show both and find with the client whether the rule, the reading or the prediction is wrong; amend and check again.

**Limits.** VDG is research software, and no interpreter has been shown to conform to Draft 4 by anyone other than its author. Some phenomena are represented only in part. Where the client does not want a formal model, the plain-language rules with their CDG identifiers are enough for steps 4 and 6, but steps 5 and 7 then cannot be done.

Two agents of the same model can make the same error, so agreement between the two rules files is limited evidence. Where no second rules file can be written, record why in `second_rules_file` and say so in `procedure.md`.

## Step 4. Assess the process against the patterns

**Purpose.** Record which arrangements the process has, using the test questions of the pattern catalogue.

**Read.** `list_releases` for the catalogue version, then `search` with type `pattern` and `get_item` for each pattern. Select the families that bear on the class: for example, Authority and its change for approval procedures, Collective choice for committees, and Automated agents where AI agents take part. Explain to the client which families you selected and why. Record each pattern you considered, selected or not, with the reason (`patterns_considered`); a reviewer who selects differently can then compare reasons, not only lists.

**Do.** For each pattern selected:

1. Read its requirement and its test questions (`competency_questions`), with the statement of how absence is read.
2. Read the section "Use with a client" of its page (`read_page` at `/patterns/dgp-nnn/`): one interview question for each test question, the answer that shows the arrangement is in place, and the records to ask for (use data at the version in pins.json, RM-DGP-09). Put each interview question to the client in the client's terms, and cite it as the catalogue's restatement. Mark any further change you make to it as your interpretation.
3. Answer it from the process description, the rules and the material. Cite the source of each answer.
4. Where an answer cannot be found, follow [undeterminable-answers.md](undeterminable-answers.md).
5. Answer every test question of the pattern, not only the one that seems to decide it.
6. Give one finding for the pattern: `present`, `present-in-part`, `absent` or `not-determinable`. A finding is `not-determinable` when an answer that decides it is not determinable; a pattern is not `absent` because the written rules are silent.

**Write.** The assessment register in `advice-record.json` (`findings`), and the patterns considered (`patterns_considered`).

**Confirm.** The client decides which findings matter for its objectives (`findings[].matters`). Where a reviewer took part, the reviewer derives the findings again without seeing yours; record both and how each difference was settled.

**Limits.** The catalogue describes arrangements; it does not prescribe good governance. An absent pattern is a description, not a defect. All patterns are candidates without external human validation. Say so whenever you present findings.

## Step 5. Compare practice with the rules

**Purpose.** Where records of past decisions exist, check them against `rules.vdg`.

**Ask.** For records of a sample of past decisions in the class: minutes, approval registers, purchase order logs, system exports. Ask which sources were searched, so that the coverage of the sample is stated.

**Read.** The history intake format `vdg-intake/0.1` through `read_page` (`/specification/intake/`): the three sheets about, actors and acts, the short acts, how missing and ambiguous records are marked, the mapping of logs, and the answer of the intake check. The design choices and the owner's rulings are in VDG proposal 0107.

**Do.**

1. Enter the records as rows of the intake format, with their sources. Mark a record that should exist and was not found as `missing`, and a record that can be read in more than one way as `ambiguous`, with one row per reading.
2. Send the intake, any logs with their mappings, and `rules.vdg` to `check_intake`. It checks every combination of readings. [rules-file.md](rules-file.md) says how to read the answer.
3. Report each departure with its rule, its acts and the checker's reason. Report a departure that holds under some readings only as resting on the records concerned. Report each recorded act that the interpreter refuses: either a record is missing or the act was done without what the rules require, and the check cannot tell which.

**Write.** The departures in `advice-record.json` (`departures`), and the checks in `checks`.

**Confirm.** The client decides, for each departure, whether it reflects a fault in practice, a fault in the written rule or an informal practice it accepts.

**Limits.** A history shows what information was recorded, not whether people used it. A missing record is not evidence that an act did not happen. The sample the client releases determines what can be found. Only the gaps that are marked are tested.

## Step 6. Develop options

**Purpose.** For each finding or departure the client selected, draft arrangements that would address it, including no change.

**Read.** The patterns as the parts of an option, through `get_item`. The mechanism and system records of the catalogue (MR and SR identifiers) are not published on the site at the pinned version; do not cite them. DGC propositions through `search` with type `proposition`, each with its `kind` (explanatory, normative, conceptual or evaluative), its `applicability` and its status as a reading of the essays. DGSF only where an option corresponds to a mechanism implemented in benchmarks B1 or B2; say that its estimates concern the benchmark model, not organizations. The section "Evidence on effects" of each pattern page in an option (`read_page` at `/patterns/dgp-nnn/`; effect evidence at the version in pins.json, RM-DGP-11). [options-table.md](options-table.md) says which records to cite and how.

**Write.** The options table ([options-table.md](options-table.md)) in `advice-record.json` (`options`). Each option names the agent, the mechanism, the target, the rationale, the conditions of applicability, the cost of operating it and how it would be evaluated. Each rationale is labelled by the kind of evidence it rests on.

**Confirm.** The client decision owner chooses one option or none (`choice`). You may state a preference with reasons as a recommendation (`recommendation`).

**Limits.** CDG gives no ranking of options. The section "Use with a client" of each pattern page states its conditions of use, its typical costs in time, people and information, and the objectives it serves or may work against (use data at the version in pins.json, RM-DGP-10). Cite them with their basis labels: a `derived` condition follows from the requirement, a `proposition` is untested, and costs describe what the arrangement requires, not measured amounts. An estimate of cost for the client's own process is yours and is labelled as such. The effect records of a pattern (effect evidence at the version in pins.json, RM-DGP-11) say what published studies and case records report about its effects. AI agents coded them from abstracts, and no person has reviewed them. Most concern a practice that is only like the pattern. The records are not summed into a weight of evidence, so they give no ground to rank options. A pattern with no record, or with no record on an objective, is not shown to lack an effect: absence of records is not evidence against it. Tell the client this when you show the table.

## Step 7. Specify and test the adopted change

**Purpose.** Write the adopted option as amended rules and test that the rules admit and refuse the histories they are meant to.

**Do.**

1. Amend the plain-language rules and `rules.vdg`. Confirm each new rule and reading as at step 3, with a readback of each policy that changed. Repeat the comparison with a second rules file where the change adds a rule whose reading the client did not settle at step 3.
2. State the property the change is meant to secure in one sentence, such as "no purchase order is raised for a request that has not been approved".
3. Write test cases of three kinds: histories the rules must admit, histories they must refuse, and histories that remove one part of the arrangement and show the property fail. The client states each expected verdict first.
4. Where step 5 produced histories, run them again under the amended rules and report what changes. A new rule was not in force when those acts took place: report what it finds as what the amended rules would have found, not as departures. Keep the rules in force as `rules-current.vdg`.
5. Write `procedure.md` from [../templates/procedure.md](../templates/procedure.md). Its sections on implementation and on records and review are completed at step 8.

**Confirm.** The client approves the specification and the test results.

**Limits.** Passing tests shows how the rules behave in the cases tested, not over all histories. The tests do not show that people will follow the rules or that decisions will improve. Properties of a distribution of decisions, such as an error rate, need a simulation, which DGSF supports only for its benchmarks.

## Step 8. Plan the implementation and the evaluation

**Purpose.** Set out how the adopted change is put into force and how it will be evaluated, before it is in force.

**Read.** `get_item` for decision implementation (DGC-0046), governance intervention (DGC-0149), decision review (DGC-0047), decision quality (DGC-0050), outcome quality (DGC-0051) and intended outcome (DGC-0012). [implementation-and-evaluation.md](implementation-and-evaluation.md) gives the parts of each plan.

**Ask.** Who adopts the change and under which of the client's rules for changing its governance; the date in force; which decisions are in progress; who keeps each record and where; who is to evaluate the change; and what result would lead the client decision owner to keep, amend or withdraw it.

**Write.** The implementation steps (`implementation`) and the evaluation plan (`evaluation_plan`), and the sections of `procedure.md` on implementation and on records and review. The evaluation plan separates decision-quality measures, judged on what was on record when each decision was taken, from outcome-quality measures, judged on what followed.

**Confirm.** The client decision owner confirms the evaluation plan before the date in force. The client, through its own procedure for changing governance, decides whether and when the change comes into force, and records the date.

**Limits.** You do not put the change into force. A before and after comparison without a comparison group cannot separate the effect of the change from other changes in the period, and the plan says so.

## After step 8

Give the client the files and a short summary: what was found, what was recommended, what the client chose, how it is to be put into force and evaluated, and what remains open. Tell the client that `advice-record.json` lets a later session continue, and that the files are the client's to keep.

Step 8 is skipped when the client adopts no option at step 6.

## Step 9. Evaluate the change

**Purpose.** At the review date, judge whether the change operated as intended, keeping decision quality apart from outcome quality.

**Ask.** For `advice-record.json` and the records of decisions since the date in force, with the sources searched, and for the outcomes the evaluation plan names.

**Do.** Follow step 9 of [implementation-and-evaluation.md](implementation-and-evaluation.md): read the plan and any recorded change to it; enter the records of the period in the intake format; run `check_intake` under `rules.vdg`; apply each decision-quality measure to what was on record at the time; record outcomes separately; place each decision in the table of decision quality against outcome quality; compare with the baseline; write `evaluation.md`.

**Write.** `evaluation` in `advice-record.json`, its checks in `checks`, and `evaluation.md` from [../templates/evaluation.md](../templates/evaluation.md).

**Confirm.** The client decision owner decides, under the decision rule of the plan, whether to keep, amend or withdraw the change.

**Limits.** The records show what was recorded. A small number of decisions supports a description of each decision, not a rate. Any further change is a recommendation for a new engagement.
