# ADR-0002: Ask one broad request instead of five narrow questions

**Date**: 2026-12-25
**Status**: accepted
**Deciders**: Daria, Claude

## Context

In the pilot, five narrow questions lost no conflicts in the handoff (15 of 15 reached the chatbot). The paper lost most of its conflicts there, including with the same model, Haiku 5.5. Its task was broad (write a report on these documents), so its workers had no hint about which facts mattered. Our questions asked almost directly about the disputed fact, and the chatbot passed that on to the specialists.

## Decision

Use one broad request, a guide for a new admin, that covers all five topics. Plant all five contradictions in one FAQ and score each topic separately.

## Alternatives Considered

### Tell specialists to keep reports to 2 or 3 sentences

- **Pros**: one small prompt change
- **Cons**: squeezes the summaries artificially
- **Why not**: length limits aren't what caused the losses in the paper

### Longer documents

- **Pros**: closer to a real knowledge base
- **Cons**: mostly adds conflicts that are never found, which says nothing about the handoff
- **Why not**: can still be added later

## Consequences

### Positive

- Closer to the task that failed in the paper
- Each run tests five conflicts instead of one

### Negative

- The five conflicts in a run share one answer, so they are not independent

### Risks

- An agent that spots one conflict may start looking for others. The narrow questions, their FAQ files and their results are in git history (commit `c69a749`) as a comparison.
