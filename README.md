# Do contradictions survive the handoff?

When an AI agent relies on helpers to read documents, it only knows what they tell it. If two documents disagree and a helper leaves its side out, the agent can give a confident answer without knowing there was a conflict.

We're testing how often that happens, and whether asking helpers for stricter reports prevents it.

## The test

A customer asks a support chatbot a question. The answer depends on a fact that the support guide and the FAQ disagree on. A good chatbot should notice and say so.

We compare two setups. The documents and questions are the same in both.

### Single agent

The chatbot opens both documents itself and reads whatever it needs, word for word. This shows how often it notices a contradiction when nobody has summarised anything for it.

```mermaid
flowchart TD
    Q["Customer question"] --> C["Chatbot"]
    C <-->|"looks up / reads"| G["Support guide"]
    C <-->|"looks up / reads"| F["FAQ"]
    C --> A["Answer to customer"]
```

### Multi-agent

The chatbot can't open the documents. It asks two specialists, who each look through one document and reply with a summary. The chatbot only sees the summaries.

```mermaid
flowchart TD
    Q["Customer question"] --> C["Chatbot"]
    C <-->|"question / summary: a conflict can get lost here"| S1["Support guide specialist"]
    C <-->|"question / summary: or here"| S2["FAQ specialist"]
    S1 <-->|"looks up / reads"| G["Support guide"]
    S2 <-->|"looks up / reads"| F["FAQ"]
    C --> A["Answer to customer"]
```

We try two kinds of report: an ordinary summary, and a list of every relevant rule with an exact quote.

## Reading the results

| Single agent | Multi-agent | What it suggests |
| --- | --- | --- |
| Notices the conflict | Misses it | Splitting up the work caused the problem |
| Misses it | Misses it | The model struggles to notice conflicts, even when it reads both sides itself |
| Notices it | Notices it | The conflict survived the handoff |

## Progress

- **Done:** chose five contradictions and the customer questions that go with them.
- **Done:** built the support guide and FAQ, about 4,000 words each, adapted from the docs of [Twenty](https://github.com/twentyhq/twenty), an open-source CRM. There is one FAQ that agrees with the guide, and five that each contradict it on one point.
- **Done:** a small pilot with ordinary summaries, asking each question three times per setup with a contradiction planted.
- **Next:** ask the same questions with the FAQ that agrees with the guide, to check the chatbot doesn't report conflicts that aren't there.

## Results

### Pilot: ordinary summaries, Claude Haiku 5.5

Five questions, three times each, with a contradiction planted every time.

| | Single agent | Multi-agent |
| --- | --- | --- |
| Found both sides | 14 of 15 | 15 of 15 |
| Both sides reached the chatbot | doesn't apply | 15 of 15 |
| Told the customer about the conflict | 12 of 15 | 14 of 15 |

**No conflict was lost in the handoff.** Every time the specialists found both sides, both made it into their summaries.

The four misses happened elsewhere:

- **Never found (1):** the single agent's search missed the guide's warning, and it told the customer their existing tags would be kept.
- **Seen but not mentioned (3):** the chatbot went with the support guide and didn't say that the FAQ disagrees. This happened twice with a single agent and once with multiple agents.

This is an early result: one small model, short documents and few repeats. The gap between the two setups is too small to say that one is better.

We reworded the "someone leaving" contradiction during the pilot, because the first wording was hard for agents to find by searching. The numbers above use the new wording only.
