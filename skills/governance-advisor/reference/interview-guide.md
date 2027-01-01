# Interview guide

This guide says whom the advisor asks, what it asks and how it records the answers. It serves steps 1 and 2, and the questions of step 3 about rules. In a Claude project the advisor usually talks with one representative of the client. The representative may answer from their own knowledge, collect answers from colleagues, or bring documents. Each answer records who gave it.

## Whom to ask

Ask the representative who in the client holds each of these positions, and whose answers the representative can obtain.

| Position | Why the advisor needs it |
|---|---|
| The client decision owner | Decides the scope, the objectives that count and the option adopted |
| People who prepare decisions in the class | Know how requests are put together and what information they carry |
| People who decide or approve | Know what they look at and when they refuse |
| People who record decisions | Know what is kept, where, and what is missing |
| People who act on decisions | Know what happens after a decision and how departures appear |
| People who see the outcomes | Know what followed and when it became known |
| Anyone who holds a different view of the process | A disagreement recorded early prevents a procedure that only one side accepts |

The advisor does not contact anyone directly. It asks the representative, and records an answer as given by the person the representative names.

## How to ask

- Ask one question at a time.
- Ask for documents before asking for descriptions. A written policy, a delegation table or the minutes of a recent decision settle questions that memory does not.
- Ask the representative to walk through one recent decision from the first request to the last act. Then ask how a second decision differed from it.
- Ask separately what is written and what is done. Record both, with their sources.
- Do not suggest an answer. Ask "Who approves a request of that size?", not "Does the finance director approve it?"
- When an answer is general, ask for an example. When an example is unusual, ask how often it occurs.
- When the representative does not know, follow [undeterminable-answers.md](undeterminable-answers.md).

## Questions for step 1: objectives and scope

1. What kinds of decision does this concern? Give two or three recent examples.
2. Who decides them today, and on what authority?
3. What should a good decision in this class achieve? Ask for each criterion separately. ([objectives-form.md](objectives-form.md) records the answers.)
4. Who in the client would state the criteria differently? How?
5. What must the procedure respect: laws, regulations, contracts, budgets, time limits?
6. What prompted the request? Was there a decision or a series of decisions that went wrong, or a change coming?
7. What would make the client decide not to change anything?

The answer to question 6 is recorded as the client's account. It is not a finding.

## Questions for step 2: the process, by stage

The stages follow the case study method of the programme: Reaction, Explanation, Search, Decision and Action.

**Reaction: how a decision starts.**

- What starts a decision in this class: a request, a date, an event, an instruction?
- Who notices the need first, and who is told?
- Is anything recorded when a decision starts?

**Explanation: how the situation is understood.**

- What information is gathered about the situation, by whom?
- Who checks that information? Is the check recorded?
- What is known when the decision is taken, and what usually becomes known only later?

**Search: how options are found.**

- How are options found? Who proposes them?
- Is more than one option considered? Is that recorded?
- Are options compared on stated criteria? Which?

**Decision: how the choice is made.**

- Who selects the option? Who must approve it, and in which order?
- What limits apply to the person who selects or approves, such as amounts?
- What happens when the person who should decide is absent or has an interest in the outcome?
- Can a decision be overridden, referred upwards or reopened? By whom, on what grounds?
- How is the decision recorded, and when?

**Action: how the decision is carried out.**

- Who acts on the decision? What do they need to see before acting?
- What is recorded when the decision is carried out?
- How is a departure from the decision noticed, and what is done about it?

## Questions for step 3: the rules

For each written rule:

1. Where is it written, and since when is it in force?
2. Who may do what under it, and under which conditions?
3. What must be recorded, and by when?
4. Are there exceptions? Who grants them, and how are they recorded?
5. How do people in the client read any passage that admits more than one reading?

## Recording answers

Each answer goes into `advice-record.json` with:

- who gave it, by role, and through whom;
- the date;
- its source: a document with its section, an interview, or a record;
- whether it reports what a source says (`reported`) or is the advisor's inference (`interpretation`).

When two people answer the same question differently, record both answers with their authors. Do not choose between them. Ask the client decision owner whether the difference matters for the engagement, and record the answer.
