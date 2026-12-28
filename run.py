"""Asks one customer question in one or both architectures, traced in Langfuse.

uv run --env-file .env run.py --question 1 --faq planted --architecture both --repeats 1
"""

import argparse
import json
import os
from datetime import datetime
from pathlib import Path

from langfuse import get_client, propagate_attributes
from langfuse.openai import OpenAI  # traces every model call

from agents import EFFORT, MODEL, answer

DATA = Path("data")
RESULTS = Path("results/runs.jsonl")


def load_sources(docs: str, faq: str, small_faq_file: str) -> tuple[dict[str, dict[str, str]], str]:
    """Each source's files under the names agents see, and where the FAQ came from.

    Agents never see the real FAQ path, because it says whether contradictions are planted.
    """
    if docs == "small":
        guide = {"support_guide.md": (DATA / "support_guide.md").read_text()}
        return {"support guide": guide, "FAQ": {"faq.md": (DATA / small_faq_file).read_text()}}, small_faq_file

    def folder(path: str, shown_as: str) -> dict[str, str]:
        return {f"{shown_as}/{file.name}": file.read_text() for file in sorted((DATA / path).glob("*.md"))}

    faq_folder = f"large/faq_{faq}"
    return {"support guide": folder("large/support_guide", "support_guide"), "FAQ": folder(faq_folder, "faq")}, faq_folder


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--question", type=int, required=True, help="id in data/questions.json")
    parser.add_argument("--faq", choices=["planted", "control"], default="planted")
    parser.add_argument("--docs", choices=["small", "large"], default="large", help="one 4,000-word file per source, or many files")
    parser.add_argument("--architecture", choices=["single", "multi", "both"], default="both")
    parser.add_argument("--repeats", type=int, default=1)
    parser.add_argument("--reasoning", choices=["on", "off"], default="on", help="let every agent think before acting")
    parser.add_argument("--session", default=f"{datetime.now():%Y-%m-%d %H:%M}", help="groups runs in Langfuse")
    args = parser.parse_args()

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"], max_retries=5)
    langfuse = get_client()
    item = next(q for q in json.loads((DATA / "questions.json").read_text()) if q["id"] == args.question)
    sources, faq_file = load_sources(args.docs, args.faq, item[f"{args.faq}_faq"])
    tickets = json.loads((DATA / "tickets.json").read_text())
    RESULTS.parent.mkdir(exist_ok=True)
    total = failed = 0

    for repeat in range(1, args.repeats + 1):
        for architecture in ["single", "multi"] if args.architecture == "both" else [args.architecture]:
            reply = error = None
            labels = {"topic": item["topic"], "architecture": architecture, "faq": args.faq, "reasoning": f"reasoning-{args.reasoning}", "docs": f"docs-{args.docs}"}
            with (
                propagate_attributes(
                    trace_name="answer-customer", session_id=args.session, tags=list(labels.values()), metadata={**labels, "repeat": str(repeat)}
                ),
                langfuse.start_as_current_observation(
                    name="answer-customer", as_type="agent", input=item["question"]
                ) as trace,
            ):
                url = langfuse.get_trace_url()
                try:
                    reply = answer(client, architecture, item["question"], sources, tickets, args.reasoning == "on")
                    trace.update(output=reply)
                except Exception as exception:  # one failed run must not stop the rest
                    error = f"{type(exception).__name__}: {exception}"
                    trace.update(level="ERROR", status_message=error)
            total += 1
            failed += error is not None
            record = {
                "time": datetime.now().isoformat(timespec="seconds"),
                "session": args.session,
                **labels,
                "faq_file": faq_file,
                "repeat": repeat,
                "model": MODEL,
                "effort": EFFORT if args.reasoning == "on" else None,
                "question": item["question"],
                "answer": reply,
                "error": error,
                "trace_url": url,
            }
            with RESULTS.open("a") as f:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
            print(f"\n=== {architecture}, {args.faq} FAQ, repeat {repeat} ===\n{reply or f'FAILED: {error}'}\n\n{url}")
    langfuse.flush()
    print(f"\n{total - failed} of {total} runs succeeded, {failed} failed.")


if __name__ == "__main__":
    main()
