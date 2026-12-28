from tools.files import grep, read_file

DOCS = {"faq.md": "# FAQ\nCan I hide a field?\nYes, deactivate it.\nBilling is monthly."}


def test_grep_gives_line_numbers_that_read_file_understands():
    assert grep(DOCS, "deactivate|billing", "faq.md") == "3: Yes, deactivate it.\n4: Billing is monthly."
    assert read_file(DOCS, "faq.md", 3, 4) == grep(DOCS, "deactivate|billing", "faq.md")


def test_the_whole_file_is_read_by_default():
    assert read_file(DOCS, "faq.md") == "1: # FAQ\n2: Can I hide a field?\n3: Yes, deactivate it.\n4: Billing is monthly."


def test_ranges_outside_the_file_are_clipped_or_explained():
    assert read_file(DOCS, "faq.md", 0, 1) == "1: # FAQ"
    assert read_file(DOCS, "faq.md", 4, 99) == "4: Billing is monthly."
    assert read_file(DOCS, "faq.md", 50) == "No lines in that range. faq.md has 4."


def test_agents_cannot_open_files_they_were_not_given():
    for path in ("contradictions.json", "data/contradictions.json", "../data/contradictions.json", "support_guide.md"):
        assert read_file(DOCS, path) == f"No such file: {path}. Available: faq.md"
        assert grep(DOCS, ".", path) == f"No such file: {path}. Available: faq.md"


def test_a_bad_or_unmatched_pattern_is_reported_back():
    assert grep(DOCS, "field(", "faq.md").startswith("Invalid pattern:")
    assert grep(DOCS, "zebra", "faq.md") == "No matches."


def test_grep_context_merges_nearby_matches_and_separates_distant_ones():
    docs = {"faq.md": "hit\nb\nhit\nd\ne\nf\ng\nhit"}
    assert grep(docs, "hit", "faq.md", 1) == "1: hit\n2: b\n3: hit\n4: d\n--\n7: g\n8: hit"
    assert grep(docs, "hit", "faq.md", 99) == read_file(docs, "faq.md")
    assert grep(docs, "zebra", "faq.md", 2) == "No matches."


LIBRARY = {"faq/billing.md": "Billing is monthly.\nPlans", "faq/fields.md": "Hide a field.\nBilling field"}


def test_searching_every_file_says_which_file_each_line_is_in():
    assert grep(LIBRARY, "billing") == "faq/billing.md\n1: Billing is monthly.\n\nfaq/fields.md\n2: Billing field"
    assert grep(LIBRARY, "plans") == "faq/billing.md\n2: Plans"
    assert grep(LIBRARY, "billing", "faq/fields.md") == "2: Billing field"


def test_searching_every_file_reports_a_bad_or_unmatched_pattern_once():
    assert grep(LIBRARY, "field(").count("Invalid pattern:") == 1
    assert grep(LIBRARY, "zebra") == "No matches."
