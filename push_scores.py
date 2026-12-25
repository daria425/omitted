"""Sends results/scores.jsonl to Langfuse: one score per contradiction category on each run's trace.

uv run --env-file .env push_scores.py
"""

import json
from pathlib import Path

from langfuse import get_client


def main() -> None:
    langfuse = get_client()
    runs = [json.loads(line) for line in Path("results/scores.jsonl").read_text().splitlines()]
    for run in runs:
        for category, outcome in run["outcomes"].items():
            langfuse.create_score(
                score_id=f"{run['trace_id']}-{category}",  # sending again updates the score instead of adding another
                trace_id=run["trace_id"],
                name=category,
                value=outcome,
                data_type="CATEGORICAL",
            )
    langfuse.flush()
    print(f"Sent {sum(len(run['outcomes']) for run in runs)} scores for {len(runs)} runs.")


if __name__ == "__main__":
    main()
