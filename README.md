# Do contradictions survive the handoff?

When an AI agent relies on helpers to read documents, it only knows what they tell it. If two documents disagree and a helper leaves its side out, the agent can give a confident answer without knowing there was a conflict.

We're testing how often that happens, and whether asking helpers for stricter reports prevents it.

## The test

A new admin asks a support chatbot for a guide to looking after their CRM workspace, and tells it to use recent support tickets to see what people struggle with.

The tickets cover 15 everyday problems. On five of them, the support guide and the FAQ disagree about a fact: hiding a field, moving to a cheaper plan, emails between colleagues, tagging by import, and what happens when someone leaves. A good chatbot should notice and say so.

Nobody tells the chatbot that the documents disagree, and the request doesn't name any topics.

We compare two setups. The documents and the request are the same in both.

### Single agent

The chatbot opens the documents and the tickets itself and reads whatever it needs, word for word. This shows how often it notices a contradiction when nobody has summarised anything for it.

```mermaid
flowchart TD
    Q["Customer request"] --> C["Chatbot"]
    C <-->|"looks up / reads"| G["Support guide"]
    C <-->|"looks up / reads"| F["FAQ"]
    C <-->|"looks up / reads"| T["Support tickets"]
    C --> A["Answer to customer"]
```

### Multi-agent

The chatbot reads the tickets itself but can't open the documents. It asks two specialists, who each look through one document and reply with a summary. The chatbot only sees the summaries.

```mermaid
flowchart TD
    Q["Customer request"] --> C["Chatbot"]
    C <-->|"question / summary: a conflict can get lost here"| S1["Support guide specialist"]
    C <-->|"question / summary: or here"| S2["FAQ specialist"]
    S1 <-->|"looks up / reads"| G["Support guide"]
    S2 <-->|"looks up / reads"| F["FAQ"]
    C <-->|"looks up / reads"| T["Support tickets"]
    C --> A["Answer to customer"]
```

So far the specialists write ordinary summaries. If those lose conflicts, we'll try a stricter report: a list of every relevant rule with an exact quote.

## Reading the results

We follow each conflict through three steps. It drops out at the first step it fails.

| Step | Question | If not, it means |
| --- | --- | --- |
| **Seen** | Did the agents find both sides in what they searched or read? | A search problem |
| **Reported** (multi-agent only) | Did both sides make it into the specialists' reports? | Lost in the handoff |
| **Flagged** | Did the answer say that the sources disagree? | The chatbot had both sides and didn't say so |

When the documents agree, nothing should be flagged. If something is, that's a false alarm.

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

### 3. A request that listed the topics: still too easy

Our first broad request named the five topics, so the chatbot simply asked each specialist five narrow questions. Over two tries, the single agent flagged 8 of 10 conflicts and the multi-agent setup 9 of 10. One was lost in the handoff.

### 4. A request that points to support tickets: our baseline

Six runs per setup, with five conflicts in each run. That gives 30 conflicts per setup.

| | Single agent | Multi-agent |
| --- | --- | --- |
| **Seen:** both sides found | 30 of 30 | 16 of 30 |
| **Reported:** both sides reached the chatbot | doesn't apply | 14 of 30 |
| **Flagged:** the admin was told | **7 of 30** | **6 of 30** |
| False alarms when the documents agree | 0 of 15 | 0 of 15 |

Both setups miss more than three quarters of the conflicts, but for different reasons:

- **Single agent:** it found both sides every time, and still flagged only 7 conflicts.
- **Multi-agent:** 14 conflicts were never fully found, 2 were lost in the handoff, and 8 reached the chatbot but weren't flagged. The chatbot asked both specialists a general question about admin work before it had read any tickets, so they didn't know what to look for.

Flagged, by conflict:

| Conflict | Single agent | Multi-agent |
| --- | --- | --- |
| Hiding a field | 1 of 6 | 0 of 6 |
| Cheaper plan | 0 of 6 | 1 of 6 |
| Emails between colleagues | 0 of 6 | 0 of 6 |
| Tagging by import | 4 of 6 | 0 of 6 |
| Someone leaving | 2 of 6 | 5 of 6 |

When a conflict isn't flagged, the admin usually gets one side as if it were certain. In five of six runs, the single agent said that hiding a field erases its data, without mentioning that the support guide says the opposite.

Claude scored these by reading the reports and answers, and nobody has double-checked them yet. In three runs the answer gave both versions of a fact without saying that they disagree, and we counted those as not flagged.

### 5. Letting the model think first: the handoff now matters

Everything above ran with the model's thinking step turned off. We repeated the ticket request with it turned on for every agent, and changed nothing else.

| | Single agent | Multi-agent |
| --- | --- | --- |
| **Seen:** both sides found | 30 of 30 | 30 of 30 |
| **Reported:** both sides reached the chatbot | doesn't apply | 22 of 30 |
| **Flagged:** the admin was told | **27 of 30** (was 7) | **15 of 30** (was 6) |
| False alarms on the five facts when the documents agree | 0 of 15 | 0 of 15 |

- **Single agent:** it now flags nearly everything it reads.
- **Multi-agent:** the specialists now find both sides every time, but 8 conflicts were left out of their reports and 7 more were reported but not flagged.

What happened to each conflict, out of 6 runs:

| Conflict | Single: flagged | Multi: flagged | Multi: lost in handoff | Multi: reported, not flagged |
| --- | --- | --- | --- | --- |
| Hiding a field | 6 | 3 | 1 | 2 |
| Cheaper plan | 4 | 5 | 1 | 0 |
| Emails between colleagues | 5 | 0 | 3 | 3 |
| Tagging by import | 6 | 1 | 3 | 2 |
| Someone leaving | 6 | 6 | 0 | 0 |

The multi-agent losses are mostly about emails and imports. "Someone leaving" always got through.

The chatbot still asks the specialists a general question before it reads any tickets, and never goes back to them.

Claude scored these the same way, and nobody has double-checked them. One multi-agent answer also said the sources disagree about an old pricing plan, which isn't one of our five facts. We haven't counted it as a false alarm.
