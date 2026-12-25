"""The helpdesk tools agents use. A ticket's category is for scoring only, so agents are never shown it."""


def _summary(ticket: dict) -> str:
    return f"#{ticket['id']} | {ticket['date']} | {ticket['team']} | {ticket['status']} | {ticket['subject']}"


def search_tickets(tickets: list[dict], query: str = "") -> str:
    """One line per ticket containing any word of the query, newest first. No query lists them all."""
    words = query.lower().split()
    found = [t for t in tickets if not words or any(w in f"{t['subject']} {t['message']}".lower() for w in words)]
    newest_first = sorted(found, key=lambda t: (t["date"], t["id"]), reverse=True)
    return "\n".join(_summary(t) for t in newest_first) or "No matching tickets."


def get_ticket(tickets: list[dict], id: int) -> str:
    """The full ticket. A wrong id comes back as text so the agent can try again."""
    for ticket in tickets:
        if ticket["id"] == id:
            return f"{_summary(ticket)}\n\n{ticket['message']}"
    return f"No such ticket: {id}."
