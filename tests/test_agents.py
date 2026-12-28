from types import SimpleNamespace

import pytest

from agents import Tool, call_tool, file_tools, run_agent

TOOLS = {tool.name: tool for tool in file_tools({"faq.md": "Billing is monthly."})}


@pytest.mark.parametrize(
    "name, arguments, reply",
    [
        ("search", "{}", "No such tool: search. Available: list_files, grep, read_file"),
        ("grep", '{"file": "faq.md", ', "Invalid arguments: not valid JSON"),
        ("grep", '["faq.md"]', "Invalid arguments: expected a JSON object"),
        ("grep", "", "Invalid arguments: missing pattern"),
        ("read_file", '{"file": "faq.md", "page": 2}', "Invalid arguments: unknown page"),
        ("read_file", '{"file": "faq.md", "start_line": "1"}', "Invalid arguments: start_line must be of type integer"),
    ],
)
def test_malformed_tool_calls_are_explained_to_the_agent(name, arguments, reply):
    assert call_tool(TOOLS, name, arguments).startswith(reply)


def test_a_failing_specialist_fails_the_run_instead_of_being_reported_as_text():
    def fail(question):
        raise RuntimeError("specialist gave no answer")

    tool = Tool("ask", "", {"question": {"type": "string"}}, ["question"], fail)
    with pytest.raises(RuntimeError, match="specialist gave no answer"):
        call_tool({"ask": tool}, "ask", '{"question": "Is billing monthly?"}')


def test_an_empty_answer_counts_as_a_failure():
    message = SimpleNamespace(tool_calls=None, content="", model_dump=lambda **_: {})
    response = SimpleNamespace(choices=[SimpleNamespace(finish_reason="stop", message=message)])
    completions = SimpleNamespace(create=lambda **_: response)
    client = SimpleNamespace(chat=SimpleNamespace(completions=completions))
    with pytest.raises(RuntimeError, match="empty answer"):
        run_agent(client, "chatbot", "", "Is billing monthly?", [])
