# ADR-0004: Link test data by category and score each conflict in three steps

**Date**: 2026-12-25
**Status**: accepted
**Deciders**: Daria, Claude

## Context

One request now tests five contradictions at once, and the topics come from support tickets (ADR-0003). We need to know which ticket belongs to which contradiction, and where each conflict drops out. Our first results table mixed these up, with labels like "seen, not mentioned" and "reported, not mentioned" side by side.

## Decision

**Categories.** Every contradiction and every ticket has a category: `fields`, `billing`, `email`, `import` or `members`. Tickets about anything else are `other`. The category links the two files and is only used for scoring. The ticket tools never show it.

**Scoring.** Each conflict in each run gets a yes or no at every step, and drops out at its first no:

1. **Seen:** both sides appeared in what the agents searched or read. If not, it is a search problem.
2. **Reported** (multi-agent only): both sides were in the specialists' reports. If not, it was lost in the handoff.
3. **Flagged:** the answer says the sources disagree. If not, the chatbot had both sides and didn't say so.

When a conflict isn't flagged, we also note what the admin was told: the guide's side, the FAQ's side, or nothing. In control runs, anything flagged is a false alarm.

## Alternatives Considered

### Show agents the category, like tags in a real helpdesk

- **Pros**: realistic
- **Cons**: five named groups plus "other" gives our topics away
- **Why not**: it would hint at what we are testing

### Only score whether the conflict was flagged

- **Pros**: simplest
- **Cons**: can't tell a handoff loss from a chatbot that saw both sides and stayed quiet
- **Why not**: that difference is the point of the experiment

## Consequences

### Positive

- Every miss has one cause, and the two architectures can be compared step by step

### Negative

- "Reported" and "flagged" need someone to read the text, so scoring is slower than a keyword check

### Risks

- "Seen" only shows that a line was in a tool result, not that the model paid attention to it
