# Writing the rows by hand

Use this file when the skill has no script. The intake is one JSON object with `format`, `about`, `actors` and `acts`. You send it in the argument `intake` of `check_intake`.

## One row for each act

Every row has `record`, `date`, `actor`, `source` and `act`. Add `time` if the message shows it. Then add what the act needs:

| What happened | `act` | Other fields |
|---|---|---|
| A decision was opened | `open-decision` | `decision`, `text` |
| Someone received authority on a decision | `grant-authority` | `decision`, `item` (the actor), `value` (`decides`, `approves` or `regulates`) |
| An option was put forward | `add-option` | `decision`, `item` (the option), `text` |
| Something was recorded as a tag | `assert` | `args`: `{"predicate": "tag", "tuple": [subject, tag]}` |
| An amount was recorded | 2 rows: `record-attribute`, then `set-current-attribute` | `args`, as in the example |
| An option was chosen | `select` | `decision`, `item` (the selection), `value` (the option) |
| An approver answered | `approve` | `item` (the selection), `value` |
| The organization committed itself | `commit` | `item` (the selection) |

- **Amounts.** Write the value as a whole number in quotation marks, in the unit that its definition names. Give each recorded value its own `id`, and use the same `id` as the `value` of the second row.
- **Several acts in one message.** Name the rows `M1-a`, `M1-b` and so on, and give `M1` as the source of each.
- **Missing record.** Add `"status": "missing"` to the row.
- **Ambiguous record.** Write 2 rows with the same `record` and `"status": "ambiguous"`. The first has `"reading": "A"` and the act. The second has `"reading": "B"` and `"act": "none"`.
- **Uncertain amount.** Only the row `set-current-attribute` takes the status. The row `record-attribute` stays as recorded.
- **Setup rows.** Put them first, named `SETUP-01`, `SETUP-02` and so on. Use the date of `from` in `about`, the administrator as the actor, and `procedure setup` as the source. Keep their `args` exactly as the setup records give them.
- **Setup rows from a test history.** Take `actor` from each attempt, and `act` from its `op`. For `grant-authority` and `revoke-authority`, write `decision`, `item` (from `actor` in the arguments) and `value` (from `role`). For `create-node` with only `id` and `text`, write `record-text` with `item` and `text`. For any other act, copy the arguments into `args`.

## Example

This is a complete intake for 1 hypothetical decision. Record M4 is ambiguous, and the legal review is missing. The procedure's setup records are left out. They would define `yearly-price` and come first.

```json
{
  "format": "vdg-intake/0.2",
  "about": {"format": "vdg-intake/0.2", "organisation": "client-1", "subject": "Supplier contracts", "from": "2026-09-01", "until": "2026-10-09", "sources_examined": "9 messages, M1 to M9"},
  "actors": [
    {"kind": "person", "actor": "contracts-desk", "administrator": true, "access": "owner"},
    {"kind": "person", "actor": "buyer"},
    {"kind": "person", "actor": "plant-head"}
  ],
  "acts": [
    {"record": "M1-a", "date": "2026-09-07", "actor": "contracts-desk", "source": "M1", "act": "open-decision", "decision": "d1", "text": "Which cleaning supplier?", "time": "11:05"},
    {"record": "M1-b", "date": "2026-09-07", "actor": "contracts-desk", "source": "M1", "act": "assert", "args": {"predicate": "tag", "tuple": ["d1", "supplier-contract"]}, "time": "11:05"},
    {"record": "M1-c", "date": "2026-09-07", "actor": "contracts-desk", "source": "M1", "act": "grant-authority", "decision": "d1", "item": "buyer", "value": "decides", "time": "11:05"},
    {"record": "M1-d", "date": "2026-09-07", "actor": "contracts-desk", "source": "M1", "act": "grant-authority", "decision": "d1", "item": "plant-head", "value": "approves", "time": "11:05"},
    {"record": "M1-e", "date": "2026-09-07", "actor": "contracts-desk", "source": "M1", "act": "add-option", "decision": "d1", "item": "offer-a", "text": "Offer A", "time": "11:05"},
    {"record": "M1-f", "date": "2026-09-07", "actor": "contracts-desk", "source": "M1", "act": "add-option", "decision": "d1", "item": "offer-b", "text": "Offer B", "time": "11:05"},
    {"record": "M1-g", "date": "2026-09-07", "actor": "contracts-desk", "source": "M1", "act": "record-attribute", "args": {"id": "offer-a-yearly-price-m1-7", "fields": {"subject": "offer-a", "definition": "yearly-price", "cell": {"state": "entered", "value": {"kind": "integer", "value": "42000", "unit": [["EUR", 1]]}}}}, "time": "11:05"},
    {"record": "M1-h", "date": "2026-09-07", "actor": "contracts-desk", "source": "M1", "act": "set-current-attribute", "args": {"subject": "offer-a", "definition": "yearly-price", "value": "offer-a-yearly-price-m1-7"}, "time": "11:05"},
    {"record": "M4", "date": "2026-09-15", "actor": "contracts-desk", "source": "M4", "act": "assert", "args": {"predicate": "tag", "tuple": ["d1", "conflict-declared"]}, "time": "09:40", "status": "ambiguous", "reading": "A"},
    {"record": "M4", "status": "ambiguous", "reading": "B", "act": "none", "source": "M4"},
    {"record": "legal-review", "date": "2026-09-21", "actor": "contracts-desk", "source": "implied by M5", "act": "assert", "args": {"predicate": "tag", "tuple": ["d1", "legal-reviewed"]}, "status": "missing"},
    {"record": "M7", "date": "2026-09-30", "actor": "buyer", "source": "M7", "act": "select", "decision": "d1", "item": "choice", "value": "offer-a"},
    {"record": "M8", "date": "2026-10-02", "actor": "plant-head", "source": "M8", "act": "approve", "item": "choice", "value": "yes"},
    {"record": "M9", "date": "2026-10-05", "actor": "buyer", "source": "M9", "act": "commit", "item": "choice"}
  ]
}
```

## Check the rows before you send them

An error here can let a rule pass untested, and the answer won't show it. Go through the list row by row.

1. Every actor named in a row, a grant or the bearer of a norm is in `actors`. 1 actor has `"administrator": true`.
2. Every record has a name of its own. Only the 2 readings of an ambiguous record share one.
3. The rows are in order of date, and of time within a date. Every date falls within `from` and `until`.
4. `from` is at least 1 day before the earliest norm begins. No norm begins after the first act. If one does, ask which version of the procedure applied.
5. Each uncertain record holds 1 uncertain act. At most 6 records are uncertain, which gives 64 readings.
6. The setup rows hold the norms you expect. If they hold none, rules kept as norms are not tested. Say so in the report.
7. Every name in the rules and the norms, such as a tag or an actor, is in a row with the same spelling. For each one that isn't, decide if the fact is absent or the spelling differs.
8. If several actors hold `approves` on a decision, a commitment needs a yes from each of them. Keep only the grants that the procedure requires.
9. The rules you send have no comments. A comment runs from `#` to the end of its line. A `#` inside quotation marks is not a comment, so leave it.

Count the rows and the readings. Each uncertain record doubles the readings. Compare both numbers with `counts` in the answer.
