# ADR-0001: Agents open the documents themselves

**Date**: 2026-12-25
**Status**: accepted
**Deciders**: Daria, Claude

## Context

The chatbot needs information from the support guide and the FAQ. We want it to work like a real AI support system, and we want to see where a contradiction gets lost: never read, read but not reported, or reported but not mentioned.

## Decision

Agents get two file tools, `grep` and `read_file`. The single agent can open both documents. In the multi-agent architecture, each specialist can open only its own document, and the chatbot can open neither.

## Alternatives Considered

### Paste the documents into the prompt

- **Pros**: simplest, and nothing can be missed when reading
- **Cons**: not how a system with a real knowledge base works
- **Why not**: too far from a real support chatbot

### A search tool that returns the best matching sections

- **Pros**: closest to support bots with thousands of articles
- **Cons**: if the search misses a section, that is our code failing, not the agent
- **Why not**: we would be testing our search tool. We built this first, then removed it.

## Consequences

### Positive

- What gets read is the agent's own choice, so a miss is a real agent mistake
- Less code of our own that could affect the result

### Negative

- Large support bots usually rely on a search system, so our results may not carry over to them

### Risks

- The documents are about 4,000 words, so agents may simply read them in full. That is fine for testing the handoff, but tells us little about finding information in large knowledge bases.
