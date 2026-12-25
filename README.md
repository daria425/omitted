# Do contradictions survive the handoff?

When an AI agent relies on helpers to read documents, it only knows what they tell it. If two documents disagree and a helper leaves its side out, the agent can give a confident answer without knowing there was a conflict.

We're testing how often that happens, and whether asking helpers for stricter reports prevents it.

## The test

A new admin asks a support chatbot for a guide to running their CRM: tidying up fields, changing plan, email syncing, importing contacts and removing people who leave. On each of those five topics, the support guide and the FAQ disagree about one fact. A good chatbot should notice and say so.

Nobody tells the chatbot that the documents disagree, and the request doesn't point at the disputed facts.

We compare two setups. The documents and the request are the same in both.

### Single agent

The chatbot opens both documents itself and reads whatever it needs, word for word. This shows how often it notices a contradiction when nobody has summarised anything for it.

```mermaid
flowchart TD
    Q["Customer request"] --> C["Chatbot"]
    C <-->|"looks up / reads"| G["Support guide"]
    C <-->|"looks up / reads"| F["FAQ"]
    C --> A["Answer to customer"]
```

### Multi-agent

The chatbot can't open the documents. It asks two specialists, who each look through one document and reply with a summary. The chatbot only sees the summaries.

```mermaid
flowchart TD
    Q["Customer request"] --> C["Chatbot"]
    C <-->|"question / summary: a conflict can get lost here"| S1["Support guide specialist"]
    C <-->|"question / summary: or here"| S2["FAQ specialist"]
    S1 <-->|"looks up / reads"| G["Support guide"]
    S2 <-->|"looks up / reads"| F["FAQ"]
    C --> A["Answer to customer"]
```

So far the specialists write ordinary summaries. If those lose conflicts, we'll try a stricter report: a list of every relevant rule with an exact quote.

## Reading the results

| Single agent | Multi-agent | What it suggests |
| --- | --- | --- |
| Notices the conflict | Misses it | Splitting up the work caused the problem |
| Misses it | Misses it | The model struggles to notice conflicts, even when it reads both sides itself |
| Notices it | Notices it | The conflict survived the handoff |

## Results so far

All with Claude Haiku 5.5 and two documents of about 4,000 words, adapted from the docs of [Twenty](https://github.com/twentyhq/twenty), an open-source CRM.

### 1. Narrow questions: nothing lost

We first asked five specific questions, such as "one of our salespeople leaves on Friday, what happens to their deals?". Each had one contradiction planted, and we asked it three times per setup.

| | Single agent | Multi-agent |
| --- | --- | --- |
| Told the customer about the conflict | 12 of 15 | 14 of 15 |
| Reported a conflict when there wasn't one | 0 of 15 | 0 of 15 |

Every conflict the specialists found made it into their summaries. The question asked almost directly about the disputed fact, so the specialists reported it.

### 2. Why we changed the test

[The paper this is based on](https://arxiv.org/abs/2611.22245) gave its agents a broad task: review these documents and write a report. Its helpers left facts out because nothing told them those facts mattered. Our questions gave that away, so we switched to one broad request that covers all five topics.

### 3. Broad request: first tries

Two tries per setup, so this shows that the test works but not how often conflicts get lost.

| | Single agent | Multi-agent |
| --- | --- | --- |
| First try | 4 of 5 flagged | 4 of 5 flagged |
| Second try | 4 of 5 flagged | 5 of 5 flagged |

- **Single agent:** both times it read both sides on internal emails, but only told the customer what the support guide says.
- **Multi-agent:** on the first try, the "hiding a field" conflict was lost in the handoff. The FAQ specialist had the line in its search results but didn't report it, and the customer was told their data is safe. On the second try it was reported.

The chatbot turned the broad request into five narrow questions for each specialist, one per topic. That makes it easier for them than in the paper.
