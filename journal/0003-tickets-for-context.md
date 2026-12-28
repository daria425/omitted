# ADR-0003: Let support tickets bring up the topics

**Date**: 2026-12-25
**Status**: accepted
**Deciders**: Daria, Claude

## Context

The first broad request (ADR-0002) listed the five topics. The chatbot turned it into five narrow questions per specialist, so it was not really broad, and a new admin would not know to ask it that way.

## Decision

The request names no topics and points to recent support tickets instead. Fifteen tickets sit in a helpdesk with two tools: search (subjects only) and open one ticket. Five tickets link to a contradiction by category and ten are about other things. The chatbot reads the tickets itself in both architectures, so the only difference between them is who opens the documents.

## Alternatives Considered

### A third specialist that reads the tickets

- **Pros**: the chatbot can't forward each ticket as a narrow question
- **Cons**: changes two things at once compared with the single agent. It also adds a summary step that has nothing to do with the conflicts
- **Why not**: we built this first and ran it 9 times, then removed it. Those results are in commit `a2b11d9` (planted: 18 of 30 seen, 14 reported, 8 flagged)

### Only the five linked tickets

- **Pros**: less data to write
- **Cons**: the tickets become the list of topics again
- **Why not**: same reason

## Consequences

### Positive

- Closer to a real request and a real helpdesk
- We can see where each topic drops out: ticket, source, report or answer

### Negative

- The answer may skip a topic, which has to be counted separately
- The tickets don't shape the questions yet. In all 9 runs after we removed the tickets specialist, the multi-agent chatbot asked both document specialists a general question first and read the tickets afterwards. It never went back to them

### Risks

- Agents see subjects first and may never open a ticket
- The chatbot may turn tickets into narrow questions, which loses fewer conflicts. A real system would do the same, so we measure it
