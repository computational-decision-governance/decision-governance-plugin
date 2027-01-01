# The rule-writing loop

You write the rules file, and you can write one that runs but states a procedure other than the client's. Programme proposal 0005 (Part E) names four kinds of error that remain when an AI agent writes rules, and gives each a check. This file says how you carry out the four checks at step 3, and again at step 7 for the amended rules. [rules-file.md](rules-file.md) says how to write the rules file itself.

| Error | Check | Who confirms | Recorded in |
|---|---|---|---|
| The rules file runs but states a procedure other than the client's | Readback: you write the rules file back in plain language, policy by policy, and set it beside the rules the client stated | Client decision owner, on the plain-language text | `readback` |
| A vague passage is read one way without saying so | Interpretive choices: each question of reading, with the reading chosen and the readings not chosen | Client decision owner chooses each reading | `readings` |
| One modeller is wrong | A second rules file, written independently from the same material; the two files are compared on the same histories | You, then the client for each difference of reading | `second_rules_file` |
| The rules give verdicts the client did not intend | Test histories whose verdict the client states before you run `check` | Client decision owner | `tests`, `checks` |

The four checks are done in this order: readings while you write, the readback once the file is written, the second rules file once the readback is confirmed, and the tests last, under both files. A correction found by one check is made in the rules file and the later checks are run on the corrected file.

## 1. Interpretive choices

A question of reading arises where a passage of the client's material admits more than one rule, or where the rules file has to fix something the material leaves open.

1. Record each as C1, C2 and so on, with the passage, the question, each reading and who holds it, if anyone in the client does.
2. Include the choices that the rules file forces and the material does not settle. Examples: whether a limit is inclusive; whether a condition such as an absence must be recorded or need only be true; whether a rule applies to decisions in progress; which of two dates counts. A choice fixed by a rule template is a choice of reading too.
3. Ask the client decision owner to choose. Do not choose for the client. Where the client cannot choose yet, keep the question open and say which rules depend on it.
4. Record the readings not chosen. They are part of the advice: a later review may find that another reading was the one people followed.

## 2. Readback

The readback tests the rules file, not your memory of the rules. Write it from the file.

1. For each policy and each norm of `rules.vdg`, and for each grant of authority among the setup acts, write one sentence in the client's terms that says what the file makes a departure, or who the file lets act. Write it from the code: name what the policy reads, such as an amount, an approval by whom, an act that took effect, a tag recorded on the decision. Do not copy the plain-language rule.
2. Where the file depends on something being recorded, say so in the sentence, for example "unless the record shows that the chief financial officer is absent". A rule about a fact and a rule about a record of that fact are different rules.
3. Set each sentence beside the plain-language rule it is meant to state. Mark each pair `same`, `narrower`, `wider` or `different`, and say in one sentence what differs.
4. List anything the client stated that no policy or setup act states, and anything the file states that the client did not.
5. Show the client the readback and the differences. The client confirms each readback sentence or says what is wrong. For a difference, the client decides whether the rule, the reading or the file is to change; you then change the file and write the readback of what changed again.

A readback marked `same` everywhere is still confirmed by the client. You may misread your own code in the same way you miswrote it; the client reads the readback without the code.

## 3. The second rules file

A second modeller writes a rules file from the same material without seeing yours. The comparison finds encoding errors, and readings that only one modeller saw.

**Who writes it.** Use the first means available:

1. Where you can start a separate agent that has no access to your context and your files, such as a subagent in Claude Code, give it the brief and nothing else.
2. Otherwise, ask the client, or the answerable person, to open a new conversation outside the engagement project, with this skill enabled and the connector added, attach the files the brief lists, and paste the brief. A conversation inside the project would see `rules.vdg` among the project files.
3. Where the client has a second advisor or a modeller of its own, that person may write it instead.

Record who wrote it, by which means, and what it was given.

**What it is given.** Write the brief from [../templates/second-modeller-brief.md](../templates/second-modeller-brief.md). It contains:

- the engagement's class of decisions and the passages of the client's material that state the rules, with their source references;
- the history vocabulary: the genesis, the actor roles, the class word, the names of the attributes and tags the records can show, and the setup acts that every history starts with;
- the instruction to write its own plain-language rules, its own list of interpretive choices with the readings it chose, and `rules-second.vdg`.

It is not given `rules.vdg`, your plain-language rules, your readings, your readback, the client's choices or your test cases. The history vocabulary is shared, so that both files can be checked on the same histories. An error in the vocabulary is therefore not found by the comparison; the readback is the check on it.

**Comparing the two files.**

1. **Readings.** Compare the second modeller's choices with yours. A question that only one modeller raised is a new interpretive choice: put it to the client. A question both raised and answered differently is shown to the client with both answers.
2. **Rules.** Compare the plain-language rules. Note a rule that one file states and the other does not, or states as not expressible.
3. **Verdicts.** Run every test history of the engagement under both files with `check`, and the second modeller's own test cases if it wrote any. List each history on which the verdicts, the failed rules or the refused acts differ. For each difference, find which file departs from the client's rule as confirmed in the readback.
4. **Resolution.** A difference of encoding is resolved by you, by correcting the file that is wrong; say which. A difference of reading goes to the client. Record each difference, its kind and how it was resolved, in `second_rules_file.differences`.

The second rules file is kept as `rules-second.vdg` with the engagement's files. It is not the rules file of the advice and is not amended at step 7 unless the comparison is repeated.

**Limits.** Two agents of the same model, given the same skill, can make the same error. The comparison shows differences; agreement between them is weaker evidence than agreement between modellers who work differently. Record which model wrote each file where the client's account shows it. Where no second rules file is written, record why in `second_rules_file` and say so in `procedure.md`.

## 4. Test histories confirmed by the client

The tests check that the rules file gives the verdicts the client intends. The client's prediction comes first.

1. **Coverage.** Write, for each rule in the rules file, at least one case it should admit and one it should refuse. Add a case at each limit, such as an amount equal to a threshold, and a case for each reading chosen, built so that the reading not chosen would give the other verdict.
2. **Prediction.** Describe each case to the client in one sentence of its own terms. Ask for the expected verdict and the rule it turns on. Record the prediction, who gave it and the date before you call `check`.
3. **Check.** Run `check` under `rules.vdg`, and under `rules-second.vdg` once it exists. For a rule on the order of acts, call `check` with `each: true` (or `check_intake` with `each: true` on records) and read the timeline, as [rules-file.md](rules-file.md) says.
4. **Disagreement.** Where the verdict differs from the prediction, show both. Find with the client which of four things explains it: the rule as written in the file, the reading chosen, the prediction, or a difference of form, such as an order refused by the interpreter where the client expected a departure. Record the explanation in the test's `note` and change what is wrong.
5. **Agreement.** A test that agrees still shows only how the file behaves in that case.

At step 7, add the cases of the adopted change, including the case that removes one part of the arrangement and shows the stated property fail.
