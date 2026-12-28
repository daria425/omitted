"""The documents are the experiment: a stray contradiction or a missing planted one would spoil every run."""

import json
from pathlib import Path

import pytest

from agents import answer
from run import load_sources

CONTRADICTIONS = json.loads(Path("data/contradictions.json").read_text())
QUESTION = json.loads(Path("data/questions.json").read_text())[0]


def sources(docs, faq):
    return load_sources(docs, faq, QUESTION[f"{faq}_faq"])[0]


def text(files):
    return "\n".join(files.values())


@pytest.mark.parametrize("docs", ["small", "large"])
def test_each_side_of_every_contradiction_is_only_where_it_belongs(docs):
    planted, control = sources(docs, "planted"), sources(docs, "control")
    for contradiction in CONTRADICTIONS:
        for quote in contradiction["guide_says"]:
            assert quote in text(planted["support guide"])
        for quote in contradiction["planted_faq_says"]:
            assert quote in text(planted["FAQ"])
            assert quote not in text(control["FAQ"])
        for quote in contradiction["control_faq_says"]:
            assert quote in text(control["FAQ"])


@pytest.mark.parametrize("docs", ["small", "large"])
def test_the_faqs_differ_only_in_the_planted_lines(docs):
    planted, control = sources(docs, "planted")["FAQ"], sources(docs, "control")["FAQ"]
    assert planted.keys() == control.keys()
    planted_lines, control_lines = text(planted).splitlines(), text(control).splitlines()
    assert len(planted_lines) == len(control_lines)
    changed = [line for line, original in zip(planted_lines, control_lines) if line != original]
    quotes = [quote for c in CONTRADICTIONS for quote in c["planted_faq_says"]]
    assert len(changed) == len(quotes)
    assert all(any(quote in line for quote in quotes) for line in changed)


@pytest.mark.parametrize("docs", ["small", "large"])
def test_file_names_do_not_reveal_that_contradictions_are_planted(docs):
    assert sources(docs, "planted")["FAQ"].keys() == sources(docs, "control")["FAQ"].keys()
    for files in sources(docs, "planted").values():
        assert not any(word in name for name in files for word in ("planted", "control", "v0", "v6"))


def test_each_specialist_can_only_open_its_own_source(monkeypatch):
    given = {}

    def run_agent(client, name, system, message, tools, reasoning=False):
        given[name] = {tool.name: tool for tool in tools}
        for tool in tools:
            if tool.kind == "agent":
                tool.run(question="?")
        return ""

    monkeypatch.setattr("agents.run_agent", run_agent)
    answer(None, "multi", "?", sources("large", "planted"), [])
    guide, faq = (given[name]["list_files"].run() for name in ("support_guide_specialist", "faq_specialist"))
    assert "support_guide/billing.md" in guide and "faq/" not in guide
    assert "faq/billing.md" in faq and "support_guide/" not in faq
    assert "read_file" not in given["chatbot"] and "grep" not in given["chatbot"]
