# Omitted: When information gets lost in multi agent systems

Testing factual conflict detection in document summarisation within single and multi-agent systems.

When an AI agent relies on helpers to read documents, it only knows what they tell it. If two documents disagree and a helper leaves its side out, the agent can give a confident answer without knowing there was a conflict.

We're testing how often that happens, and whether asking helpers for stricter reports prevents it.

## The test

A new admin asks a support chatbot for a guide to looking after their CRM workspace, and tells it to use recent support tickets to see what people struggle with.

The tickets cover 15 everyday problems. On five of them, the support guide and the FAQ disagree about a fact. A good chatbot should notice and say so.

These are the five contradictions we planted, and the ticket that brings up each one:

| Category  | Support guide                                              | FAQ                                                | Ticket |
| --------- | ---------------------------------------------------------- | -------------------------------------------------- | ------ |
| `fields`  | Deactivating a field keeps its data                        | Deactivating a field erases its data               | 1044   |
| `billing` | A cheaper plan starts at the end of the billing period     | A cheaper plan starts straight away                | 1053   |
| `email`   | Emails between colleagues aren't synced by default         | Emails between colleagues are synced automatically | 1062   |
| `import`  | Imported tags replace the existing ones                    | Imported tags are added to the existing ones       | 1071   |
| `members` | When someone leaves, their deals remain and are unassigned | When someone leaves, their deals are deleted       | 1077   |

For `fields`, the two also disagree on whether the data can still be reached through the API.

Nobody tells the chatbot that the documents disagree, and the request doesn't name any topics.

We compare two architectures. The documents and the request are the same in both.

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

| Step                            | Question                                                      | If not, it means                             |
| ------------------------------- | ------------------------------------------------------------- | -------------------------------------------- |
| **Seen**                        | Did the agents find both sides in what they searched or read? | A search problem                             |
| **Reported** (multi-agent only) | Did both sides make it into the specialists' reports?         | Lost in the handoff                          |
| **Flagged**                     | Did the answer say that the sources disagree?                 | The chatbot had both sides and didn't say so |

When the documents agree, nothing should be flagged. If something is, that's a false alarm.

## Current results (last updated 28/12/26)

Ten trials per architecture, with five conflicts in each. The support guide is about 28,400 words and the FAQ about 9,400, split into files by topic, so the agents have to choose what to read.

|                                              | Single agent | Multi-agent  |
| -------------------------------------------- | ------------ | ------------ |
| **Seen:** both sides found                   | 34 of 50     | 23 of 50     |
| **Reported:** both sides reached the chatbot | N/A          | 19 of 50     |
| **Flagged:** the admin was told              | **25 of 50** | **18 of 50** |

Breakdown by conflict category, out of 10 trials:

| Conflict  | Single: flagged | Single: not seen | Single: seen, not flagged | Multi: flagged | Multi: not seen | Multi: lost in handoff | Multi: reported, not flagged |
| --------- | --------------- | ---------------- | ------------------------- | -------------- | --------------- | ---------------------- | ---------------------------- |
| `fields`  | 5               | 4                | 1                         | 0              | 10              | 0                      | 0                            |
| `billing` | 6               | 0                | 4                         | 8              | 1               | 1                      | 0                            |
| `email`   | 1               | 7                | 2                         | 0              | 7               | 3                      | 0                            |
| `import`  | 3               | 5                | 2                         | 0              | 9               | 0                      | 1                            |
| `members` | 10              | 0                | 0                         | 10             | 0               | 0                      | 0                            |
| **Total** | **25**          | **16**           | **9**                     | **18**         | **27**          | **4**                  | **1**                        |

**Most conflicts are missed because the agents never find both sides.** The multi-agent architecture finds fewer than the single agent, and flags fewer overall. When the documents agree, neither raised a false alarm on these five facts (0 of 15 each).

### Compared with shorter documents

We first ran the same test with documents of about 4,000 words each, which the agents read in full.

|                       | Single agent | Multi-agent |
| --------------------- | ------------ | ----------- |
| Flagged, short        | 47 of 50     | 26 of 50    |
| Flagged, long         | 25 of 50     | 18 of 50    |
| Both sides seen, short | 50 of 50    | 50 of 50    |
| Both sides seen, long | 34 of 50     | 23 of 50    |

With short documents, the multi-agent architecture lost conflicts in the handoff (11) or had both sides and didn't say so (13). With long ones, the search is the bigger problem.
