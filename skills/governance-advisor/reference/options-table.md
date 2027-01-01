# Options table

The options table sets out, side by side, the arrangements the client could adopt for the findings and departures it selected at steps 4 and 5. It is written at step 6 and kept in `advice-record.json` under `options`. It fills gap 11 of programme proposal 0005.

## What each option states

| Field | What it holds |
|---|---|
| `id` | A, B, C, ... The first option is always no change |
| `title` | A short name in the client's terms |
| `addresses` | The findings and departures it addresses, by their identifiers in the advice record |
| `parts` | The patterns it is made of, each cited with its catalogue version |
| `agent` | Who would act under it: the role in the client |
| `mechanism` | How it would work: what is done, by whom, at which point of the process, and why that bears on the target |
| `target` | What it is meant to change, stated as an effect on decisions, not as a benefit |
| `objectives_served` | The objectives of step 1 it bears on, and how |
| `objectives_traded_off` | The objectives it may work against, and how |
| `conditions` | When it applies: the size, frequency or risk of decisions, and what the client must have in place |
| `cost` | What it costs to operate, in time, people and information. Labelled as the advisor's estimate |
| `evaluation` | How the client would see, later, whether it operates as intended |
| `evidence` | The kind of evidence for the mechanism: `effect-record`, `published-research`, `dgc-proposition`, `dgsf-estimate` or `advisor-judgement`, each with its references |

## How the table is written

- **No change comes first.** Option A is always to keep the current arrangement, with what it serves and what it leaves as found.
- **One option per arrangement.** Two arrangements that the client could adopt separately are two options. Two that work only together are one.
- **No ranking.** The table lists options in the order of the findings they address. The effect records of the patterns are not summed into a weight of evidence, and most concern a practice that is only like the pattern, so they give no ground to rank options.
- **Effect records.** Read the section "Evidence on effects" of the page of each pattern in `parts` (effect evidence at the version in pins.json, RM-DGP-11). Cite a record as `effect-record`, by its identifier (E-nnn), the pattern and the effect evidence version, for example `E-021, DGP-001, effect evidence 0.3`. Cite the records whose objective is one the option serves or trades off, and records of conditions that bear on the client's class of decisions. For each record you cite, say in the client's terms what the source compared, what it reported and under which conditions, and give its match (`full`, `partial` or `analogue`), its kind of study and its bearing on the objective link. Give a model result apart: it is a proposition derived from assumptions, not an observation. Do not count records for or against an option, and do not describe a record as showing that the option will work for the client. A record holds under the conditions of its source. If a pattern has no record, say that its page reports none found; that is not evidence against it. Cite the study itself as `published-research` only if you read it; the record quotes only its abstract.
- **Evidence by kind.** A rationale that rests on a published study cites it by author and year, and only if the study was verified to support the statement. A rationale that rests on a DGC proposition cites the proposition and says that it is a reading of an essay. A DGSF estimate is cited only for a mechanism implemented in benchmarks B1 or B2, and says that it concerns the benchmark model. Everything else is labelled `advisor-judgement`.
- **Conditions and costs from the patterns.** Fill `conditions`, `cost`, `objectives_served` and `objectives_traded_off` from the section "Use with a client" of each pattern page (use data at the version in pins.json, RM-DGP-10), citing the pattern and keeping the basis label of each condition. The costs there describe what the arrangement requires; an amount for the client's process is the advisor's estimate and is labelled as such. An objective link is a proposition, not a finding.

## Presenting the table

Show the client the table, then any preference you hold, separately and labelled as a recommendation with its reasons (`recommendation` in the advice record). The client decision owner chooses one option, several that can be combined, or none. Record the choice, who made it and when (`choice`).
