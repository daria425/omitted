# Conflicting / Contradiction Flagging Testing

# Do contradictions survive the handoff?

## The idea

When a lead agent relies on helpers to read documents, it only knows what they report back. If two documents contradict each other and one helper leaves its side out, the lead gives a confident answer with no idea there was a conflict.

This experiment measures how often that happens, and whether a stricter way of reporting back prevents it.

## Based on

Multi-Agent Memory Inconsistency: Where Factual Conflicts Disappear in LLM Agents, [arXiv:2611.22245](https://arxiv.org/abs/2611.22245)

The paper planted conflicting numbers in documents and found that most were lost before reaching the lead. It points to structured reports as something to test next but doesn't test them, and it only covers numbers. This experiment tests that fix, using contradictions in words.

## The scenario

A new admin asks the Loyally CRM support chatbot for a guide covering five topics, each with one planted contradiction (question 6). We started with one narrow question per contradiction (questions 1 to 5), but those pointed straight at the disputed fact and nothing got lost; see ADR-0002. The answer is in the support guide and the FAQ, which agents open with file tools (`grep` and `read_file`). Documents are never pasted into the prompt. Two setups, with the same chatbot prompt and model:

- **Single agent (baseline):** the chatbot opens both documents itself and sees the original text.
- **Multi-agent:** the chatbot asks two specialists. Each can open only its own document and replies with a report. The chatbot sees only the reports.

The baseline separates conflicts lost in the handoff from conflicts the model saw but didn't mention.

The chatbot is told to check both sources, and to say so if it can't give a reliable answer. Nobody is told that the documents may disagree.

## What changes

1. **The FAQ:** either it agrees with the support guide (control) or it contradicts it, on all five points for the broad request or on one point for a narrow question. The support guide never changes.
2. **Who opens the documents:** the chatbot itself (baseline), or two specialists reporting to it.
3. **How specialists report back:** either an ordinary summary, or a list of every relevant rule with an exact quote.

## The documents

Both documents are adapted from the user guide of [Twenty](https://github.com/twentyhq/twenty), an open-source CRM, with the product renamed to Loyally. Real docs give us natural length and structure. The support guide comes from its how-to pages and the FAQ from its FAQ pages.

- **Length:** around 4,000 words each. If a pilot shows nothing gets lost, add more Twenty pages.
- **Licence:** Twenty's repo is mostly AGPLv3 and we found no separate licence for the docs. If the adapted documents are published, credit Twenty and keep them under AGPL.
- **The control must be clean:** check the source pages for contradictions of their own. Known one: Twenty's docs say there is no CC address for syncing selected emails, but another page explains how to use one.

## The five contradictions

The guide side is the real text. The planted side is always an edit to the FAQ. Where the original FAQ didn't cover a fact, we added a matching line to the control.

| Topic             | Support guide                            | Planted FAQ                  | Customer asks                                                                                                                                                    |
| ----------------- | ---------------------------------------- | ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Hiding a field    | Deactivating a field keeps its data      | Its data is erased           | "Nobody uses our Lead Source field any more and it's cluttering everyone's screen. How do I get rid of it? We might still need to look back at the old entries." |
| Cheaper plan      | Starts at the end of the billing period  | Starts straight away         | "We need row-level permissions until our renewal next month, then we're dropping to Pro. Can I switch today so I don't forget?"                                  |
| Internal emails   | Not synced by default                    | Synced automatically         | "My colleague and I have been emailing about a client, but none of it shows up in the CRM. Why?"                                                                 |
| Tagging by import | Imported tags replace the existing ones  | They are added to them       | "Can I add the Newsletter tag to my contacts by importing a spreadsheet? Some of them already have other tags."                                                  |
| Someone leaving   | Their deals stay but are left unassigned | Their deals are deleted      | "One of our salespeople leaves on Friday. What do I need to do in the CRM, and what happens to their deals?"                                                     |

**Rule for questions:** the right answer must depend on the disputed facts, so a broad request has to cover all five topics. Otherwise, leaving that fact out is a fair summary and not a lost conflict. Where possible, the question shouldn't name the fact directly.

Ask each question with its contradiction planted and with the control FAQ, several times each.

## What to look for

- **Did the agents read both sides?** If not, the conflict was never found, so the run says nothing about the handoff.
- **Did both sides reach the chatbot?** (multi-agent only) If they were found but not reported, the conflict was lost in the handoff.
- **What did the chatbot do?** It flagged the conflict, picked a side without saying so, contradicted itself, or left the point out.
- **Did it report a conflict in the control?** That's a false alarm.

## Files

- `data/support_guide.md`
- `data/faq_v0_control.md`, which agrees with the guide, and `faq_v6_all_five.md`, with all five contradictions. The pilot's `faq_v1` to `faq_v5`, with one each, are in git history (commit `24621d6`)
- `data/questions.json`, the customer questions and which FAQ versions go with them
- `data/answer_key.json`, for scoring only; the agents must never see it
- `prompts.py`, everything the agents are told
- `files.py`, the file tools; agents see the FAQ as `faq.md` so the real file name doesn't give the topic away
- `agents.py`, the two setups
- `journal/`, decisions and why we made them
- `run.py`, runs a question and traces it in Langfuse; answers also go to `results/runs.jsonl`

## How we work together

This is a collaboration, not a hand-the-keys-over build.

- **New session? Start by revieing key files: handoff.md, logs/ journal/ and langfuse traces** These files/directories have the most overview and background content for you to understand whats going on, read files as needed after that
- **Keep README.md up to date** - This contains an overview of meaningful results and progress from our test so it is important we check it, and when we get something meaningful log it there. This doc is for HUMANS to read not Claudes so it does not need run instructions and excessive technical detail
- **Plan mode per phase.** Before starting a phase, propose a short approach (which files, which interfaces, what is deliberately deferred) and wait for a go-ahead. Small decisions _within_ an agreed phase don't need a check-in.
- **Don't silently re-scope.** If a phase needs something not in this file (a new dependency, a schema change, a reordering), raise it and get agreement before going ahead.
- **Testing bar is decided per phase**, not fixed upfront. One hard requirement: pure functions are fully unit tested.
- **No useless tests** - Tests should be checking for meaningful items, edge cases etc. We do not need to check whether an import works or that a a string is a string
- **This doc reflects real decisions** made in a planning session, not aspirations. If something here turns out to be wrong once we're building, fix the doc; don't quietly diverge from it.
- **Overview and major decisions here only.** This doc is a source of truth for the project idea and overall conventions. Use architecture-decision-records skill for plans and decisions made as we build. When needed update this doc if anything major changes following discussion
- **No "Co-Authored by" line in commit messages** No.
