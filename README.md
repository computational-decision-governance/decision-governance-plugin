# Decision Governance

This plugin helps you design a decision procedure, record what is done under it, and check whether a decision followed it. It is for people who set or apply the rules for a class of decisions in an organization, such as spending approvals, grant awards or supplier selection.

The plugin contains 3 skills and 1 connector. The connector gives Claude the content of the [Decision Governance site](https://decisiongovernance.ivanjureta.com) and its check tools. Each skill tells Claude how to use them for one task.

| Skill | What it does | What you get |
|---|---|---|
| `governance-advisor` | Takes you through 9 steps, from the current procedure to a tested change and its evaluation. You confirm each step. | A written procedure, a rules file that can be checked, and a record of the advice |
| `governance-recorder` | Records each act under a procedure in force, with its source. Checks an act before you take it, and the record at the times you set. | A record of acts, a log and departures reports |
| `governance-checker` (experimental) | Reads the emails, chats and minutes about 1 decision, and checks them against your procedure. | A report with the result, the gaps and at most 5 questions |

## Set up the plugin

In Claude on the web or in the desktop app:

1. Add the plugin.
2. Open the plugin's page and find **Connectors**.
3. Add or connect **decision-governance**. It needs no account and no key.

On Team and Enterprise plans, an owner of the organization adds the connector first.

In Claude Code, the connector loads with the plugin. To see its state, enter `/mcp`.

## Examples

Replace the details with your own.

- **Design a procedure:** "Our managers approve equipment purchases by email, and some orders go out before the approval. Help us set a procedure for purchases over $10,000."
- **Check a procedure you have:** "Here is our procedure for awarding grants. Which decision rights does it leave unclear?"
- **Check an act before you take it:** "I am in procurement. May the order for the delivery van be raised now?" Attach the procedure, its rules file and the record so far.
- **Check a past decision:** "Did we follow our procedure when we approved this loan?" Attach the procedure, its rules file, its setup records and the messages.

The site has [step-by-step guides](https://decisiongovernance.ivanjureta.com/start/) and [example conversations](https://decisiongovernance.ivanjureta.com/examples/).

## What the plugin sends and runs

- **Connector:** Claude sends requests to `https://decisiongovernance.ivanjureta.com/mcp` and to no other service. A request holds search words, an identifier, a page address, or the rules and records needed for a check.
- **Your documents:** The skills tell Claude to keep your documents, messages and notes in your own Claude account and files. They tell Claude to use roles in place of people's names in what it sends. Read each request before you approve it.
- **Storage:** The server discards the rules and records after it answers. It counts requests from each address to limit their rate. The [privacy page](https://decisiongovernance.ivanjureta.com/privacy/) gives the details.
- **Code:** The checker skill includes 1 Python script, `build_intake.py`. Claude can run it to turn its reading into rows for the check. The script reads and writes files, and makes no network request.
- **Changes:** All 7 tools of the connector only read. The plugin has no hooks, and doesn't change your settings.

## Limits

- The advisor hasn't been used with an organization yet. All 3 skills have been tested on hypothetical cases only.
- AI agents wrote most of the site's content other than the essays, and no outside expert has reviewed it. The patterns are candidates, not established practice.
- A check holds under the rules file and the records you give. It doesn't show that the records are true, or that a decision was good.
- You answer for what you do with the result. The plugin doesn't give legal, audit or other professional advice.

## Solve a problem

| Problem | What to do |
|---|---|
| Claude says the connector isn't available | Open the plugin's page, and connect **decision-governance** under **Connectors**. In Claude Code, enter `/mcp` and reconnect it. |
| Claude doesn't use the skill you want | Name it in your request, such as "Use the governance checker". |
| The server refuses a request because of its rate limit | Wait the number of seconds that the message gives, then try again. |
| You installed the skills from the site before | Remove those copies, so that Claude doesn't see each skill twice. |

## Get help

Open an [issue](https://github.com/computational-decision-governance/decision-governance-plugin/issues) to report a problem or ask a question. Issues are public, so don't include your organization's documents or records.

To report a security problem in private, use [Report a vulnerability](https://github.com/computational-decision-governance/decision-governance-plugin/security/advisories/new).

## Terms

The [licence](LICENSE) lets anyone install and use the plugin. Changing it or passing it on needs written permission. The site's [terms of use](https://decisiongovernance.ivanjureta.com/agents/#terms-of-use) apply to the content that the connector returns.
