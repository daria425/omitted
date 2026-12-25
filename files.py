"""The file tools agents use. Each agent can only open the documents it was given."""

import re


def _numbered(lines: list[str], numbers) -> str:
    return "\n".join(f"{n}: {lines[n - 1]}" for n in numbers)


def grep(documents: dict[str, str], file: str, pattern: str) -> str:
    """Matching lines with their line numbers. Mistakes come back as text so the agent can try again."""
    if file not in documents:
        return f"No such file: {file}. Available: {', '.join(documents)}"
    try:
        regex = re.compile(pattern, re.IGNORECASE)
    except re.error as error:
        return f"Invalid pattern: {error}"
    lines = documents[file].splitlines()
    return _numbered(lines, [n for n, line in enumerate(lines, 1) if regex.search(line)]) or "No matches."


def read_file(documents: dict[str, str], file: str, start_line: int = 1, end_line: int | None = None) -> str:
    """The whole file, or an inclusive range of lines, with line numbers."""
    if file not in documents:
        return f"No such file: {file}. Available: {', '.join(documents)}"
    lines = documents[file].splitlines()
    last = len(lines) if end_line is None else min(end_line, len(lines))
    return _numbered(lines, range(max(start_line, 1), last + 1)) or f"No lines in that range. {file} has {len(lines)}."
