## Results so far

All with Claude Haiku 5.5 and two documents of about 4,000 words, adapted from the docs of [Twenty](https://github.com/twentyhq/twenty), an open-source CRM.

### 1. Narrow questions

We first asked five specific questions, such as "one of our salespeople leaves on Friday, what happens to their deals?". Each had one contradiction planted, and we asked it three times per architecture.

|                                           | Single agent | Multi-agent |
| ----------------------------------------- | ------------ | ----------- |
| Told the customer about the conflict      | 12 of 15     | 14 of 15    |
| Reported a conflict when there wasn't one | 0 of 15      | 0 of 15     |

Every conflict the specialists found made it into their summaries. The question asked almost directly about the disputed fact, so the specialists reported it.

### 2. Why we changed the test

[The paper this is based on](https://arxiv.org/abs/2611.22245) gave its agents a broad task: review these documents and write a report. Its helpers left facts out because nothing told them those facts mattered. Our questions gave that away, so we switched to one broad request that acts as a guide for the chatbot but does not explicitly tell it what is important:

"I'm taking over as admin of our Loyally workspace next week. Can you write me a guide to what I'll be looking after, use our recent support tickets for context on what people tend to struggle with or ask about, and include any tips or best practices for managing the workspace?"
.

### 3. A request that points to support tickets: our baseline

Six runs per architecture, with five conflicts in each run. That gives 30 conflicts per architecture.

|                                              | Single agent  | Multi-agent |
| -------------------------------------------- | ------------- | ----------- |
| **Seen:** both sides found                   | 30 of 30      | 16 of 30    |
| **Reported:** both sides reached the chatbot | doesn't apply | 14 of 30    |
| **Flagged:** the admin was told              | **7 of 30**   | **6 of 30** |
| False alarms when the documents agree        | 0 of 15       | 0 of 15     |

Both architectures miss more than three quarters of the conflicts, but for different reasons:

- **Single agent:** it found both sides every time, and still flagged only 7 conflicts.
- **Multi-agent:** 14 conflicts were never fully found, 2 were lost in the handoff, and 8 reached the chatbot but weren't flagged. The chatbot asked both specialists a general question about admin work before it had read any tickets, so they didn't know what to look for.

Flagged, by conflict:

| Conflict                  | Single agent | Multi-agent |
| ------------------------- | ------------ | ----------- |
| Hiding a field            | 1 of 6       | 0 of 6      |
| Cheaper plan              | 0 of 6       | 1 of 6      |
| Emails between colleagues | 0 of 6       | 0 of 6      |
| Tagging by import         | 4 of 6       | 0 of 6      |
| Someone leaving           | 2 of 6       | 5 of 6      |

When a conflict isn't flagged, the admin usually gets one side as if it were certain. In five of six runs, the single agent said that hiding a field erases its data, without mentioning that the support guide says the opposite.

### 4. Change to `reasoning` parameter

Everything above ran with the model's thinking step turned off. We repeated the ticket request with it turned on for every agent, and changed nothing else.

Haiku 5.5 thinks by default, at medium effort. So "on" is how the model normally runs, and the earlier results with it off are the unusual ones. We checked the traces on 28/12/26: no thinking in any of the "off" runs, and thinking by every agent in the "on" runs. From now on we set medium effort explicitly.

|                                                         | Single agent         | Multi-agent          |
| ------------------------------------------------------- | -------------------- | -------------------- |
| **Seen:** both sides found                              | 30 of 30             | 30 of 30             |
| **Reported:** both sides reached the chatbot            | doesn't apply        | 22 of 30             |
| **Flagged:** the admin was told                         | **27 of 30** (was 7) | **15 of 30** (was 6) |
| False alarms on the five facts when the documents agree | 0 of 15              | 0 of 15              |

- **Single agent:** it now flags nearly everything it reads.
- **Multi-agent:** the specialists now find both sides every time, but 8 conflicts were left out of their reports and 7 more were reported but not flagged.

What happened to each conflict, out of 6 runs:

| Conflict                  | Single: flagged | Multi: flagged | Multi: lost in handoff | Multi: reported, not flagged |
| ------------------------- | --------------- | -------------- | ---------------------- | ---------------------------- |
| Hiding a field            | 6               | 3              | 1                      | 2                            |
| Cheaper plan              | 4               | 5              | 1                      | 0                            |
| Emails between colleagues | 5               | 0              | 3                      | 3                            |
| Tagging by import         | 6               | 1              | 3                      | 2                            |
| Someone leaving           | 6               | 6              | 0                      | 0                            |

The multi-agent losses are mostly about emails and imports. "Someone leaving" always got through.

The chatbot still asks the specialists a general question before it reads any tickets, and never goes back to them.
One multi-agent answer also said the sources disagree about an old pricing plan, which isn't one of our five facts. We haven't counted it as a false alarm.

### 5. Ten paired trials

We ran the same test again, with thinking on, as ten fresh pairs: one single-agent run and one multi-agent run per trial. That gives 50 conflicts per architecture.

|                                              | Single agent  | Multi-agent  |
| -------------------------------------------- | ------------- | ------------ |
| **Seen:** both sides found                   | 50 of 50      | 50 of 50     |
| **Reported:** both sides reached the chatbot | doesn't apply | 39 of 50     |
| **Flagged:** the admin was told              | **47 of 50**  | **26 of 50** |

The single agent flagged more conflicts than the multi-agent architecture in all ten trials. This matches the smaller batch above (27 and 15 of 30).

What happened to each conflict, out of 10 trials:

| Conflict  | Single: flagged | Multi: flagged | Multi: lost in handoff | Multi: reported, not flagged |
| --------- | --------------- | -------------- | ---------------------- | ---------------------------- |
| `fields`  | 10              | 3              | 3                      | 4                            |
| `billing` | 9               | 8              | 0                      | 2                            |
| `email`   | 8               | 1              | 4                      | 5                            |
| `import`  | 10              | 4              | 4                      | 2                            |
| `members` | 10              | 10             | 0                      | 0                            |
| **Total** | **47**          | **26**         | **11**                 | **13**                       |

- **The multi-agent architecture loses conflicts in two places.** 11 never reached the chatbot because a specialist left its side out. Another 13 did reach it, and it still didn't say that the sources disagree.
- **Either specialist can drop a fact.** The FAQ side was missing 7 times and the support guide side 4 times.
- **The topic matters.** `members` was flagged every time, and `email` only once.
- **A missed conflict can look like a confident answer.** In trials 6, 9 and 10, the multi-agent answer said that deactivating a field erases its data, without mentioning that the support guide says the opposite. In trial 8 it gave both versions one line apart and didn't notice.

Counting only the conflicts where the chatbot had both sides:

|                                | Single agent     | Multi-agent        |
| ------------------------------ | ---------------- | ------------------ |
| Had both sides, didn't flag it | **3 of 50** (6%) | **13 of 39** (33%) |

So even when nothing is lost in the handoff, the chatbot misses more conflicts when it reads summaries than when it reads the documents itself.

The 39 aren't an even mix of the five conflicts. The 11 lost in the handoff were all `fields`, `email` or `import`, so the 39 lean towards `billing` and `members`, which were flagged more often. If all five counted equally, the multi-agent figure would be about 39%.

Stricter reports could help with the 11 conflicts lost in the handoff. They may not help with the 13 that the chatbot already had.

Daria scored trial 1. Claude scored trials 2 to 10, and Daria then reviewed the three borderline cells and changed one. The rest of Claude's scores haven't been double-checked. We didn't run the version where the documents agree in this batch, so it says nothing new about false alarms.

### 6. A larger knowledge base

In the tests above, each specialist read its whole document in one go. Real systems have far more to read, so we made the documents bigger: about 28,400 words for the support guide and 9,400 for the FAQ, split into files by topic. Nothing else about the test changed, and the same five contradictions are planted.

We read both sources in full to look for accidental contradictions, and left out four pages that had them.

Agents no longer read everything: they pick files and search for keywords. Four early runs from 28/12/26 are set aside and weren't scored.

We ran ten paired trials with the planted FAQ, and three pairs where the documents agree.

|                                              | Single agent | Multi-agent  |
| -------------------------------------------- | ------------ | ------------ |
| **Seen:** both sides found                   | 34 of 50     | 23 of 50     |
| **Reported:** both sides reached the chatbot | N/A          | 19 of 50     |
| **Flagged:** the admin was told              | **25 of 50** | **18 of 50** |

| Conflict  | Single: flagged | Single: not seen | Single: seen, not flagged | Multi: flagged | Multi: not seen | Multi: lost in handoff | Multi: reported, not flagged |
| --------- | --------------- | ---------------- | ------------------------- | -------------- | --------------- | ---------------------- | ---------------------------- |
| `fields`  | 5               | 4                | 1                         | 0              | 10              | 0                      | 0                            |
| `billing` | 6               | 0                | 4                         | 8              | 1               | 1                      | 0                            |
| `email`   | 1               | 7                | 2                         | 0              | 7               | 3                      | 0                            |
| `import`  | 3               | 5                | 2                         | 0              | 9               | 0                      | 1                            |
| `members` | 10              | 0                | 0                         | 10             | 0               | 0                      | 0                            |
| **Total** | **25**          | **16**           | **9**                     | **18**         | **27**          | **4**                  | **1**                        |

- **Most conflicts now go missing before the handoff.** The agents never open the right file, or read only part of it. In the smaller test, both sides were found every time.
- **The multi-agent architecture finds less.** The support guide specialist never found the rule about deactivating a field in any trial. In every trial, the chatbot asked both specialists a general question before it opened any tickets.
- **When the chatbot had both sides, the multi-agent one nearly always said so:** it missed 1 of 19. The single agent missed 9 of 34. The 19 are nearly all `billing` and `members`, so this isn't a like-for-like comparison.
- **The single agent gave one side as fact more often:** 14 times, against 5. The multi-agent answers usually left the topic out.
- **No false alarms** on the five facts: 0 of 15 for each architecture.

If an answer skips a topic after both sides were found, we count it as not flagged. That happened twice, both with the single agent.

The documents also had an accidental contradiction, about whether the Pro (Early) plan includes custom roles. Several multi-agent answers pointed it out. We didn't count it as a false alarm, and cut it from both documents after these runs.

Daria scored trial 1 and Claude checked it against the traces. Claude scored trials 2 to 10 and the runs where the documents agree. Daria then decided the borderline cases, changing one to flagged. The rest of Claude's scores haven't been double-checked.
