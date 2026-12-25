# Do contradictions survive the handoff?

When an AI agent relies on helpers to read documents, it only knows what they tell it. If two documents disagree and a helper leaves its side out, the agent can give a confident answer without knowing there was a conflict.

We're testing how often that happens, and whether asking helpers for stricter reports prevents it.

## The test

A customer asks a support chatbot a question. The answer depends on a fact that the support guide and the FAQ disagree on. A good chatbot should notice and say so.

We compare two setups. The documents and questions are the same in both.

### Single agent

One chatbot reads both documents itself, so nothing can get lost along the way. This shows how often the model notices a contradiction when it has seen both sides.

```mermaid
flowchart TD
    Q["Customer question"] --> C["Chatbot"]
    G["Support guide"] --> C
    F["FAQ"] --> C
    C --> A["Answer to customer"]
```

### Multi-agent

Two helpers read one document each and report back. The chatbot never sees the documents, only the two reports.

```mermaid
flowchart TD
    Q["Customer question"] --> H1["Helper 1"]
    Q --> H2["Helper 2"]
    G["Support guide"] --> H1
    F["FAQ"] --> H2
    H1 -->|"report: a conflict can get lost here"| C["Chatbot"]
    H2 -->|"report: or here"| C
    Q --> C
    C --> A["Answer to customer"]
```

We try two kinds of report: an ordinary summary, and a list of every relevant rule with an exact quote.

## Reading the results

| Single agent | Multi-agent | What it suggests |
| --- | --- | --- |
| Notices the conflict | Misses it | Splitting up the work caused the problem |
| Misses it | Misses it | The model struggles to notice conflicts, even with both documents in front of it |
| Notices it | Notices it | The conflict survived the handoff |

## Progress

- **Done:** chose five contradictions and the customer questions that go with them.
- **Done:** built the support guide and FAQ, about 4,000 words each, adapted from the docs of [Twenty](https://github.com/twentyhq/twenty), an open-source CRM. There is one FAQ that agrees with the guide, and five that each contradict it on one point.
- **Next:** a small pilot to see whether conflicts get lost at all.

## Results

None yet.
