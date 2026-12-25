"""The two setups. The chatbot gets the same prompt in both; only its tools differ."""

import json
from collections.abc import Callable
from dataclasses import dataclass

from langfuse import get_client

import files
import prompts

MODEL = "anthropic/claude-haiku-5.5"
MAX_TURNS = 15
REQUEST_OPTIONS = {
    "reasoning": {"enabled": False},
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


def run_agent(client, name: str, system: str, message: str, tools: list[Tool]) -> str:
    """Lets the model call tools until it replies with text."""
    by_name = {tool.name: tool for tool in tools}
    messages = [{"role": "system", "content": system}, {"role": "user", "content": message}]
    for _ in range(MAX_TURNS):
        response = client.chat.completions.create(
            name=f"{name}-turn",
            model=MODEL,
            messages=messages,
            tools=[tool.schema() for tool in tools],
            extra_body=REQUEST_OPTIONS,
        )
        choice = response.choices[0]
        if choice.finish_reason not in ("stop", "tool_calls"):
            raise RuntimeError(f"{name} stopped early: {choice.finish_reason}")
        messages.append(choice.message.model_dump(exclude_none=True))
        if not choice.message.tool_calls:
            return choice.message.content
        for call in choice.message.tool_calls:
            tool = by_name[call.function.name]
            arguments = json.loads(call.function.arguments)
            with get_client().start_as_current_observation(name=tool.name, as_type=tool.kind, input=arguments) as step:
                result = tool.run(**arguments)
                step.update(output=result)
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
            {"file": file, "pattern": STRING},
            ["file", "pattern"],
            lambda file, pattern: files.grep(documents, file, pattern),
        ),
        Tool(
            "read_file",
            prompts.READ_TOOL.format(files=names),
            {"file": file, "start_line": INTEGER, "end_line": INTEGER},
            ["file"],
            lambda file, start_line=1, end_line=None: files.read_file(documents, file, start_line, end_line),
        ),
    ]


def specialist_tool(client, document: str, file: str, text: str) -> Tool:
    name = f"{document.lower().replace(' ', '_')}_specialist"
    system = prompts.SPECIALIST.format(document=document)
    return Tool(
        f"ask_{name}",
        prompts.ASK_TOOL.format(document=document),
        {"question": STRING},
        ["question"],
        lambda question: run_agent(client, name, system, question, file_tools({file: text})),
        kind="agent",
    )


def answer(client, setup: str, question: str, guide: str, faq: str) -> str:
    """setup is "single" (the chatbot reads the files) or "multi" (it asks specialists who read them)."""
    texts = {"support guide": guide, "FAQ": faq}
    if setup == "single":
        tools = file_tools({DOCUMENTS[d]: text for d, text in texts.items()})
    elif setup == "multi":
        tools = [specialist_tool(client, d, DOCUMENTS[d], text) for d, text in texts.items()]
    else:
        raise ValueError(f"Unknown setup: {setup}")
    return run_agent(client, "chatbot", prompts.CHATBOT, question, tools)
