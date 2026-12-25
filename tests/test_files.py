from tools.files import grep, read_file

DOCS = {"faq.md": "# FAQ\nCan I hide a field?\nYes, deactivate it.\nBilling is monthly."}


def test_grep_gives_line_numbers_that_read_file_understands():
    assert grep(DOCS, "faq.md", "deactivate|billing") == "3: Yes, deactivate it.\n4: Billing is monthly."
    assert read_file(DOCS, "faq.md", 3, 4) == grep(DOCS, "faq.md", "deactivate|billing")


def test_the_whole_file_is_read_by_default():
    assert read_file(DOCS, "faq.md") == "1: # FAQ\n2: Can I hide a field?\n3: Yes, deactivate it.\n4: Billing is monthly."


def test_ranges_outside_the_file_are_clipped_or_explained():
    assert read_file(DOCS, "faq.md", 0, 1) == "1: # FAQ"
    assert read_file(DOCS, "faq.md", 4, 99) == "4: Billing is monthly."
    assert read_file(DOCS, "faq.md", 50) == "No lines in that range. faq.md has 4."


def test_agents_cannot_open_files_they_were_not_given():
    for path in ("contradictions.json", "data/contradictions.json", "../data/contradictions.json", "support_guide.md"):
        assert read_file(DOCS, path) == f"No such file: {path}. Available: faq.md"
        assert grep(DOCS, path, ".") == f"No such file: {path}. Available: faq.md"


def test_a_bad_or_unmatched_pattern_is_reported_back():
    assert grep(DOCS, "faq.md", "field(").startswith("Invalid pattern:")
    assert grep(DOCS, "faq.md", "zebra") == "No matches."


def test_grep_context_merges_nearby_matches_and_separates_distant_ones():
    docs = {"faq.md": "hit\nb\nhit\nd\ne\nf\ng\nhit"}
    assert grep(docs, "faq.md", "hit", 1) == "1: hit\n2: b\n3: hit\n4: d\n--\n7: g\n8: hit"
    assert grep(docs, "faq.md", "hit", 99) == read_file(docs, "faq.md")
    assert grep(docs, "faq.md", "zebra", 2) == "No matches."
