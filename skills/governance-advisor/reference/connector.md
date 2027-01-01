# Using the Decision Governance connector

The advisor reads the programme's components only through the public site's MCP server, added to Claude as a connector. This file says which tool to use for what, how to cite what you read, and how to check the versions.

## Address and terms

- Address: `https://decisiongovernance.ivanjureta.com/mcp`. Open, without keys, rate limited per client address.
- Every result carries the site's terms of use: reading, quoting with attribution and retrieval by an assistant answering a question are permitted; copying into datasets, adaptation and model training are not. Quote what you need for the client and cite it. Do not copy whole records into the client's files.

## Tools

| Tool | Use it for |
|---|---|
| `search` | Finding concepts, propositions, patterns, relationships between pattern requirements, cases, essays, specification sections, accepted VDG proposals, rule templates and the intake format by words. Filter by `types` when you know the kind of item. |
| `get_item` | The record of one identifier: `DGC-nnnn`, `PROP-nnnn`, `DGP-nnn`, `DGP-Rnnn`, `CC-nnn`, `SRC-nnnn`, `CASE-nnnn`. The answer names the release the record belongs to. |
| `read_page` | The Markdown of a page: specification sections such as `/specification/s-9/`, VDG proposals such as `/specification/proposals/0107/`, the rule templates (`/specification/templates/` and one page per template), the intake format (`/specification/intake/`), concept and pattern pages, essays. |
| `list_releases` | The versioned data sets and their versions. Use it at the start of a session to compare with `pins.json`. |
| `check` | Running the VDG checker on a rules file and a history. It stores nothing. Send it nothing else. |
| `fill_template` | Filling a VDG rule template with the client's parameters: it returns a rules file and a history that `check` takes as they are. It stores nothing. |
| `check_intake` | Checking the client's records, entered in the intake format, against a rules file under every reading of the records marked missing or ambiguous. It stores nothing. |

## Versions

At the start of a session:

1. Read `pins.json`, packaged with this skill.
2. Call `list_releases`. Compare the concepts release with `components.concepts.release` and the latest pattern catalogue with `components.patterns.catalogue`.
3. When you first read a specification page, compare its `revision` with the first seven characters of `components.vdg.ref`.
4. When you first call `check`, compare `basis.checker` in the answer with `components.vdg.checker.version`.
5. When you first call `fill_template`, compare `version` in the answer with the template's version in `components.vdg.rule_templates.templates`. When you first call `check_intake`, compare `basis.intake` with `components.vdg.intake.version` and `basis.checker` with the checker's pin.

If all agree, record the pinned versions in `advice-record.json` (`versions`).

If any differs, the site has moved on since this skill was released. Continue with the version the site publishes, and keep the difference visible:

- Tell the client once which version differs. Say that the skill was tested with the pinned version and not with this one.
- Record the version read in `advice-record.json` (`versions`), and each difference in `versions.differences`. Cite the version read, never the pin.
- Work with one version of each component from there on. If a version changes again during the engagement, record it in the same way.
- In an engagement that continues from an earlier session, keep the steps already confirmed, with the versions they cite. If the checker, the rule templates or the intake changed since a test was run, run that test again before you rely on it. Report any verdict that changed, and do not choose between the two verdicts yourself.

Stop a step only when the work cannot be done at the published version: a tool refuses the language version of the rules file or the format of the intake, or an item this skill names no longer exists. Tell the client what was refused, and that the skill needs an update. Do not rewrite the client's files to make a refused format pass. Continue with the steps that do not depend on it, and record each stopped step in `steps` with the reason.

## Citing

Cite each item by identifier, name and version, and give its permanent address when the client may want to read it.

| Item | In prose | In `advice-record.json` |
|---|---|---|
| Concept | decision quality (DGC-0050, concepts release 1.2.0) | `{"id": "DGC-0050", "version": "concepts 1.2.0"}` |
| Proposition | PROP-0123 (concepts release 1.2.0), a reading of the essay it cites | `{"id": "PROP-0123", "version": "concepts 1.2.0"}` |
| Pattern | delegated authority (DGP-013, catalogue v0.7) | `{"id": "DGP-013", "version": "catalogue 0.7"}` |
| Pattern test question | DGP-013 Q2 (catalogue v0.7) | `{"id": "DGP-013", "question": "Q2", "version": "catalogue 0.7"}` |
| Specification section | VDG Draft 4 §6A (revision e8b8033) | `{"id": "VDG Draft 4 §6A", "version": "e8b8033"}` |
| VDG proposal | VDG proposal 0107 | `{"id": "VDG proposal 0107", "version": "e8b8033"}` |
| Rule template | approval-limits template 0.1.0 (templates 0.1, revision e8b8033) | `{"id": "VDG template approval-limits", "version": "0.1.0"}` |
| Intake format | VDG history intake, format vdg-intake/0.1 (version 0.1.0) | `{"id": "VDG intake vdg-intake/0.1", "version": "0.1.0"}` |

The permanent address of an identifier is `https://decisiongovernance.ivanjureta.com/id/<identifier>`.

State the status of what you cite. Patterns are candidates. Propositions are readings of the essays, not empirical findings. Specification sections are a research proposal, and some have had one author and no reviewer.

## What the connector does not give

At the pinned site version the following are not published, so the advisor does not use them:

- the code of VDG, including the code that fills templates and converts intakes, which the MCP server runs for you through `fill_template` and `check_intake`;
- the DGP mechanism and system records;
- the programme's full case study format.

The plain-language questions, conditions of use, typical costs and objectives of each pattern (use data at the version in pins.json, RM-DGP-09 and RM-DGP-10; since version 0.2 five entries are reviewed under RM-DGP-12, and a reviewed page says so) are published in the section "Use with a client" of each pattern page, which `read_page` returns. The coded effect records of each pattern (effect evidence at the version in pins.json, RM-DGP-11) are published in the section "Evidence on effects" of the same page. They have no pages or identifiers of their own on the site: cite a record by its identifier (E-nnn), the pattern and the effect evidence version.

Do not fill these gaps from memory. Where one matters to the client, say that the component does not yet provide it.

## When a call fails

- A rate limit answer (error -32029, or HTTP 429) gives a wait time. Wait, then retry once. Do not loop.
- If the connector cannot be reached, tell the client, keep the work done so far in `advice-record.json`, and continue only with steps that need no lookup, such as recording the client's answers.
