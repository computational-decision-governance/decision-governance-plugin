# Brief for the second rules file: {{class of decisions}}

{{Engagement identifier}} · {{date}} · Written by the advisor for the second modeller

## What you are asked to do

You are the second modeller in an engagement of the governance advisor (skill `governance-advisor`, the rule-writing loop, check 3). Write a rules file for the rules stated in the material below, without seeing the first modeller's work. Follow the skill's [rules-file.md](../reference/rules-file.md) and read the specification through the Decision Governance connector.

Do not ask for, and do not use, the first modeller's rules file, plain-language rules, readings, readback or test cases. If you are shown any of them, stop and say so.

## Material

The passages of the client's material that state the rules. Each is given with its source reference. {{Attach the files, or quote the passages. Actors are named by role.}}

| Source | Passage |
|---|---|

## History vocabulary

Use this vocabulary so that both rules files can be checked on the same histories. It is shared on purpose and is not a choice you are asked to make.

- **Genesis.** {{the genesis in the text syntax of S.9, or as JSON}}
- **Actor roles.** {{role names and what each is}}
- **Class word.** {{the word recorded by assert(predicate: tag, tuple: [decision, word])}}
- **Attributes and tags.** {{each attribute an option carries, such as amount, and each tag the records can show, such as an absence, with its meaning}}
- **Setup acts.** {{the grants of authority, bodies and norms that every history starts with}}

## What you return

1. Your rules in plain language, numbered S1, S2 and so on, each with the source passage.
2. Each question of reading you met, numbered K1, K2 and so on, with the reading you chose and the readings you did not choose.
3. `rules-second.vdg`, accepted by `check` on at least one history you write from the vocabulary.
4. Optionally, test cases of your own, as histories in the vocabulary, each with the verdict you expect.
5. The model you are, where you can say it.

Return the files to {{the person who gave you this brief}}. Do not send them to any other service than the connector's `check` tool.
