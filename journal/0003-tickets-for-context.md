# ADR-0003: Let support tickets bring up the topics

**Date**: 2026-12-25
**Status**: accepted
**Deciders**: Daria, Claude

## Context

The first broad request (ADR-0002) listed the five topics. The chatbot turned it into five narrow questions per specialist, so it was not really broad, and a new admin would not know to ask it that way.

## Decision

The request names no topics and points to recent support tickets instead. Fifteen tickets sit in a helpdesk with two tools: search (subjects only) and open one ticket. Five tickets link to a contradiction by category and ten are about other things. In the multi-agent setup a third specialist reads the tickets.

## Alternatives Considered

### Let the multi-agent chatbot read the tickets itself

- **Pros**: one specialist fewer
- **Cons**: it could forward each ticket as a narrow question
- **Why not**: that is the problem we are trying to remove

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

### Risks

- Agents see subjects first and may never open a ticket
