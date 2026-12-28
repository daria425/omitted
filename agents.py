"""The two setups. The chatbot gets the same prompt in both; only its tools differ."""

import json
from collections.abc import Callable
from dataclasses import dataclass

from langfuse import get_client

import prompts
from tools import files, tickets

MODEL = "anthropic/claude-haiku-5.5"
MAX_TURNS = 15
EFFORT = "medium"  # Haiku 5.5's own default, sent explicitly so a changed default can't alter results
REQUEST_OPTIONS = {
    "provider": {"only": ["anthropic"]},
    "usage": {"include": True},  # returns the real cost, which Langfuse records
}

# File names as the agents see them. Real FAQ file names would give the planted topic away.
DOCUMENTS = {"support guide": "support_guide.md", "FAQ": "faq.md"}

STRING = {"type": "string"}
INTEGER = {"type": "integer"}


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    parameters: dict[str, dict]
    required: list[str]
    run: Callable[..., str]
    kind: str = "tool"  # Langfuse observation type; "agent" for a specialist

    def schema(self) -> dict:
        parameters = {"type": "object", "properties": self.parameters, "required": self.required}
        return {
            "type": "function",
            "function": {"name": self.name, "description": self.description, "parameters": parameters},
        }


def call_tool(by_name: dict[str, Tool], name: str, raw_arguments: str) -> str:
    """Runs one tool call. Malformed calls come back as text so the agent can try again; real failures raise."""
    if name not in by_name:
        return f"No such tool: {name}. Available: {', '.join(by_name)}"
    tool = by_name[name]
    with get_client().start_as_current_observation(name=name, as_type=tool.kind, input=raw_arguments) as step:
        try:
            arguments = json.loads(raw_arguments or "{}")
            step.update(input=arguments)
            problem = argument_problem(tool, arguments)
        except json.JSONDecodeError as error:
            problem = f"not valid JSON ({error})"
        # The tool runs outside the try, so a specialist that fails ends the run instead of looking like a lost conflict.
        result = f"Invalid arguments: {problem}" if problem else tool.run(**arguments)
        step.update(output=result)
    return result


def argument_problem(tool: Tool, arguments) -> str | None:
    """What is wrong with the arguments, or None if the tool can run with them."""
    if not isinstance(arguments, dict):
        return "expected a JSON object"
    if missing := [name for name in tool.required if name not in arguments]:
        return f"missing {', '.join(missing)}"
    if unknown := [name for name in arguments if name not in tool.parameters]:
        return f"unknown {', '.join(unknown)}"
    types = {"string": str, "integer": int}
    for name, value in arguments.items():
        expected = tool.parameters[name]["type"]
        if not isinstance(value, types[expected]) or isinstance(value, bool):
            return f"{name} must be of type {expected}"
    return None


def run_agent(client, name: str, system: str, message: str, tools: list[Tool], reasoning: bool = False) -> str:
    """Lets the model call tools until it replies with text."""
    by_name = {tool.name: tool for tool in tools}
    messages = [{"role": "system", "content": system}, {"role": "user", "content": message}]
    for _ in range(MAX_TURNS):
        response = client.chat.completions.create(
            name=f"{name}-turn",
            model=MODEL,
            messages=messages,
            tools=[tool.schema() for tool in tools],
            extra_body={**REQUEST_OPTIONS, "reasoning": {"effort": EFFORT} if reasoning else {"enabled": False}},
        )
        choice = response.choices[0]
        if choice.finish_reason not in ("stop", "tool_calls"):
            raise RuntimeError(f"{name} stopped early: {choice.finish_reason}")
        messages.append(choice.message.model_dump(exclude_none=True))
        if not choice.message.tool_calls:
            if not choice.message.content:
                raise RuntimeError(f"{name} gave an empty answer")
            return choice.message.content
        for call in choice.message.tool_calls:
            result = call_tool(by_name, call.function.name, call.function.arguments)
            messages.append({"role": "tool", "tool_call_id": call.id, "content": result})
    raise RuntimeError(f"{name} gave no answer after {MAX_TURNS} turns")


def file_tools(documents: dict[str, str]) -> list[Tool]:
    """grep and read_file, limited to these documents (file name -> text)."""
    names = ", ".join(documents)
    file = {"type": "string", "enum": list(documents)}
    return [
        Tool(
            "grep",
            prompts.GREP_TOOL.format(files=names),
            {"file": file, "pattern": STRING, "context": INTEGER},
            ["file", "pattern"],
            lambda file, pattern, context=0: files.grep(documents, file, pattern, context),
        ),
        Tool(
            "read_file",
            prompts.READ_TOOL.format(files=names),
            {"file": file, "start_line": INTEGER, "end_line": INTEGER},
            ["file"],
            lambda file, start_line=1, end_line=None: files.read_file(documents, file, start_line, end_line),
        ),
    ]


def ticket_tools(all_tickets: list[dict]) -> list[Tool]:
    """search_tickets and get_ticket, like a helpdesk: subjects first, then one ticket at a time."""
    return [
        Tool(
            "search_tickets",
            prompts.SEARCH_TICKETS_TOOL,
            {"query": STRING},
            [],
            lambda query="": tickets.search_tickets(all_tickets, query),
        ),
        Tool(
            "get_ticket",
            prompts.GET_TICKET_TOOL,
            {"id": INTEGER},
            ["id"],
            lambda id: tickets.get_ticket(all_tickets, id),
        ),
    ]


def specialist_tool(client, document: str, tools: list[Tool], reasoning: bool) -> Tool:
    name = f"{document.lower().replace(' ', '_')}_specialist"
    system = prompts.SPECIALIST.format(document=document)
    return Tool(
        f"ask_{name}",
        prompts.ASK_TOOL.format(document=document),
        {"question": STRING},
        ["question"],
        lambda question: run_agent(client, name, system, question, tools, reasoning),
        kind="agent",
    )


def answer(
    client, setup: str, question: str, guide: str, faq: str, all_tickets: list[dict], reasoning: bool = False
) -> str:
    """setup is "single" (the chatbot reads the documents) or "multi" (it asks specialists who do)."""
    texts = {"support guide": guide, "FAQ": faq}
    if setup == "single":
        tools = file_tools({DOCUMENTS[d]: text for d, text in texts.items()})
    elif setup == "multi":
        tools = [specialist_tool(client, d, file_tools({DOCUMENTS[d]: text}), reasoning) for d, text in texts.items()]
    else:
        raise ValueError(f"Unknown setup: {setup}")
    return run_agent(client, "chatbot", prompts.CHATBOT, question, tools + ticket_tools(all_tickets), reasoning)
