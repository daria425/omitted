# ADR-0005: Test on a larger knowledge base split into files

**Date**: 2026-12-28
**Status**: accepted
**Deciders**: Daria, Claude

## Context

Each source was one file of about 4,000 words. Specialists read it all in one go, so they always saw both sides and barely had to choose what to report. Real multi-agent systems exist because there is too much to read. We want the baseline to be closer to that before trying any fixes.

## Decision

The support guide is now about 28,400 words in 11 files and the FAQ about 9,400 words in 10 files, one per topic. Agents get `list_files`, and `grep` can search all their files at once. The five planted facts, the tickets, the prompts, the model and the effort stay the same. The small documents are still there: `run.py --docs small|large`, with large as the default. Both sizes use the same tools.

The pages come from Twenty's docs at commit `e7a08dab53f2`. All of its FAQ pages are used. We left out four guide pages that bring in contradictions of their own:

- **Workflow credits:** 4 credits per user on Organization, where the billing page and FAQ say 2
- **Create relation fields:** says both that links are kept and that they are removed when a relation is deactivated
- **Limit emails imported:** explains how to CC emails in, where another page says there is no CC address
- **Prepare your CSV files:** says emails must not already exist in the CRM, where other pages say a match updates the record

## Alternatives Considered

### Make both sources 30,000 words

- **Pros**: even sources
- **Cons**: Twenty has under 10,000 words of FAQ, so we would write about 20,000 ourselves and risk accidental contradictions
- **Why not**: FAQs are usually shorter than guides anyway

### Change how the chatbot delegates at the same time

- **Pros**: also closer to real systems
- **Cons**: we couldn't tell which change moved the results
- **Why not**: it is a separate step

## Consequences

### Positive

- Agents have to choose what to open, as they would in a real knowledge base
- The control is still clean, and tests check that the FAQs differ only in the planted lines

### Negative

- Length, number of files and the search tools all changed together, so this compares two knowledge bases, not word count alone
- More conflicts may never be found, which is a search problem and not a handoff loss. "Seen" has to be scored carefully
- Small runs no longer use exactly the tools behind the first results, where `grep` had to name a file and there was no `list_files`. Commit `984042f` has those

### Risks

- The guide now states some facts in several places, above all that emails between colleagues aren't synced. Those may be easier to find than before
- Twenty's FAQ and guide describe different ways to buy credits for one month. Both work, so we don't count it as a contradiction, but an answer might mention it
- We missed one accidental contradiction, about whether the Pro (Early) plan includes custom roles. It was in the documents for the first ten trials and three controls (commit `a66a01c`), and was cut from the guide and both FAQs afterwards
