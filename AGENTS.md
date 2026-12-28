# Conflicting / Contradiction Flagging Testing

# Do contradictions survive the handoff?

## The idea

When a lead agent relies on helpers to read documents, it only knows what they report back. If two documents contradict each other and one helper leaves its side out, the lead gives a confident answer with no idea there was a conflict.

This experiment measures how often that happens, and whether a stricter way of reporting back prevents it.

## Based on

Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM Agents, [arXiv:2611.22245](https://arxiv.org/abs/2611.22245)

The paper planted conflicting numbers in documents and found that most were lost before reaching the lead. It points to structured reports as something to test next but doesn't test them, and it only covers numbers. This experiment tests that fix, using contradictions in words.

## The scenario

A new admin asks the Loyally CRM support chatbot for a guide to looking after their workspace, using recent support tickets for context. The request doesn't name any topics; the tickets are what bring up the five disputed ones (see ADR-0002 and ADR-0003).

The rules are in the support guide and the FAQ, which agents open with file tools (`list_files`, `grep` and `read_file`). The tickets are in a helpdesk, which agents use through `search_tickets` (subjects only) and `get_ticket` (one full ticket). Nothing is pasted into the prompt. Two architectures, with the same chatbot prompt and model:

- **Single agent (baseline):** the chatbot opens both documents itself and sees the original text.
- **Multi-agent:** the chatbot asks two specialists, one for the support guide and one for the FAQ. Each can open only its own document and replies with a report. The chatbot sees only the reports.

In both architectures the chatbot reads the tickets itself, so the only difference is who opens the documents.

The baseline separates conflicts lost in the handoff from conflicts the model saw but didn't mention.

The chatbot is told to check both sources, and to say so if it can't give a reliable answer. Nobody is told that the documents may disagree.

## What changes

1. **The FAQ:** either it agrees with the support guide (control) or it contradicts it on all five points. The support guide never changes.
2. **Who opens the documents:** the chatbot itself (baseline), or two specialists reporting to it.
3. **How specialists report back:** either an ordinary summary, or a list of every relevant rule with an exact quote.

## The documents

Both documents are adapted from the user guide of [Twenty](https://github.com/twentyhq/twenty), an open-source CRM, with the product renamed to Loyally. Real docs give us natural length and structure. The support guide comes from its how-to pages and the FAQ from its FAQ pages.

- **Length:** the support guide is about 28,400 words in 11 files and the FAQ about 9,400 in 10 (see ADR-0005). The first results used one file of about 4,000 words each, which we keep (`--docs small`). Reproducing those results exactly needs commit `984042f`, because the file tools have changed since.
- **Licence:** Twenty's repo is mostly AGPLv3 and we found no separate licence for the docs. If the adapted documents are published, credit Twenty and keep them under AGPL.
- **The control must be clean:** check the source pages for contradictions of their own. Known one: Twenty's docs say there is no CC address for syncing selected emails, but another page explains how to use one.

## The five contradictions

The guide side is the real text. The planted side is always an edit to the FAQ. Where the original FAQ didn't cover a fact, we added a matching line to the control.

| Category  | Support guide                                          | Planted FAQ                   | Support ticket                 |
| --------- | ------------------------------------------------------ | ----------------------------- | ------------------------------ |
| `fields`  | Deactivating a field keeps its data                    | Its data is erased            | "Lead Source field"            |
| `billing` | A cheaper plan starts at the end of the billing period | It starts straight away       | "Moving to Pro"                |
| `email`   | Emails between colleagues are not synced by default    | They are synced automatically | "Emails missing from Hartwell" |
| `import`  | Imported tags replace the existing ones                | They are added to them        | "Newsletter list"              |
| `members` | A leaver's deals stay but are left unassigned          | Their deals are deleted       | "Tom's last day"               |

The category links each contradiction to its ticket. The other ten tickets are `other`: things people ask about that are not in dispute. Agents are never shown a category, and tickets contain no replies, so they can't give away an answer.

**Rule for questions:** the right answer must depend on the disputed facts, so there is a ticket for each one. The request itself shouldn't name them. If the agents had both sides and the answer skips the topic altogether, count it as `not flagged` and note that the admin was told neither side.

Ask each question with its contradiction planted and with the control FAQ, several times each.

## What to look for

Score every conflict in every run on three steps. It drops out at the first one it fails.

| Step                            | Question                                                      | If not, it means                             |
| ------------------------------- | ------------------------------------------------------------- | -------------------------------------------- |
| **Seen**                        | Did the agents find both sides in what they searched or read? | A search problem                             |
| **Reported** (multi-agent only) | Did both sides make it into the specialists' reports?         | Lost in the handoff                          |
| **Flagged**                     | Did the answer say that the sources disagree?                 | The chatbot had both sides and didn't say so |

"Seen" always means both sides. Also note:

- **What was the admin told when nothing was flagged?** The guide's side, the FAQ's side, or nothing (topic not covered).
- **Was the ticket opened?**
- **Did it report a conflict in the control?** That's a false alarm.

## Files

- `data/large/`, the current documents: `support_guide/`, `faq_control/` and `faq_planted/`
- `data/support_guide.md`, the small support guide
- `data/faq_v0_control.md`, which agrees with the guide, and `faq_v6_all_five.md`, with all five contradictions. The pilot's `faq_v1` to `faq_v5`, with one each, are in git history (commit `4a95a92`)
- `data/questions.json`, the request and which FAQ versions go with it
- `data/tickets.json`, the support tickets
- `data/contradictions.json`, both sides of each contradiction by category, for scoring only; the agents must never see it
- `prompts.py`, everything the agents are told
- `tools/files.py`, the file tools; agents see the FAQ as `faq.md` or `faq/` so the real file name doesn't give the topic away
- `tools/tickets.py`, the helpdesk tools; they never show the category
- `agents.py`, the two architectures
- `journal/`, decisions and why we made them
- `run.py`, runs a question and traces it in Langfuse; answers also go to `results/runs.jsonl`
- `results/scores.jsonl`, what happened to each conflict in each run, scored by reading
- `push_scores.py`, sends those to Langfuse as one score per category, so runs can be filtered by them

## How we work together

This is a collaboration, not a hand-the-keys-over build.

- **New session? Start by revieing key files: handoff.md, logs/ journal/ and langfuse traces** These files/directories have the most overview and background content for you to understand whats going on, read files as needed after that
- **Result doc: https://app.notion.com/p/Trials-441ceec463a480f0adb0c03959c31d68** - Once a change is confirmed ready to be scored we store the results in the format here, we may more from this later but as is for now
- **Keep README.md & progress.md up to date** - These contain an overview of meaningful results and progress from our test so it is important we check it, and when we get something meaningful log it there. This doc is for HUMANS to read not Claudes so it does not need run instructions and excessive technical detail. README should have latest proper confirmed results and progress is essentially a work log so that we can see what we did what we tried etc. It is in some way similar to adrs in journal but is more of a living document
- **Plan mode per phase.** Before starting a phase, propose a short approach (which files, which interfaces, what is deliberately deferred) and wait for a go-ahead. Small decisions _within_ an agreed phase don't need a check-in.
- **Don't silently re-scope.** If a phase needs something not in this file (a new dependency, a schema change, a reordering), raise it and get agreement before going ahead.
- **Testing bar is decided per phase**, not fixed upfront. One hard requirement: pure functions are fully unit tested.
- **No useless tests** - Tests should be checking for meaningful items, edge cases etc. We do not need to check whether an import works or that a a string is a string
- **This doc reflects real decisions** made in a planning session, not aspirations. If something here turns out to be wrong once we're building, fix the doc; don't quietly diverge from it.
- **Overview and major decisions here only.** This doc is a source of truth for the project idea and overall conventions. Use architecture-decision-records skill for plans and decisions made as we build. When needed update this doc if anything major changes following discussion
- **Unless otherwise stated, the first 2 single and/or multi agent runs are to be scored manually by me** - Since whether a contradiction was stated isn't a binary 0-1 value, I'd like to look at the first few runs myself every time we make a change, score them, see if we agree and then scale to follow ups
- **No "Co-Authored by" line in commit messages** No.
