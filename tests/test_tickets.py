from tools.tickets import get_ticket, search_tickets

TICKETS = [
    {"id": 1, "date": "2026-12-01", "team": "Sales", "status": "open", "subject": "Old deals", "message": "Where are they?", "category": "secret"},
    {"id": 3, "date": "2026-12-09", "team": "Finance", "status": "open", "subject": "Invoice", "message": "Why two?", "category": "secret"},
    {"id": 2, "date": "2026-12-09", "team": "Sales", "status": "pending", "subject": "Logo", "message": "It looks old.", "category": "secret"},
]


def ids(listing):
    return [line.split(" ")[0] for line in listing.splitlines()]


def test_no_query_lists_every_ticket_newest_first():
    assert ids(search_tickets(TICKETS)) == ids(search_tickets(TICKETS, "  ")) == ["#3", "#2", "#1"]


def test_search_matches_any_word_in_the_subject_or_message():
    assert ids(search_tickets(TICKETS, "OLD")) == ["#2", "#1"]
    assert ids(search_tickets(TICKETS, "two missing")) == ["#3"]
    assert search_tickets(TICKETS, "refund") == "No matching tickets."


def test_the_message_is_only_shown_when_a_ticket_is_opened():
    assert "Where are they?" not in search_tickets(TICKETS)
    assert "Where are they?" in get_ticket(TICKETS, 1)
    assert get_ticket(TICKETS, 99) == "No such ticket: 99."


def test_agents_never_see_the_category():
    assert "secret" not in search_tickets(TICKETS) + get_ticket(TICKETS, 1)
    assert search_tickets(TICKETS, "secret") == "No matching tickets."
