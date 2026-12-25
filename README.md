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
- **Next:** a small pilot to see whether conflicts get lost at all.

## Results

None yet.
