"""The file tools agents use. Each agent can only open the documents it was given."""

import re


def _numbered(lines: list[str], numbers) -> str:
    return "\n".join(f"{n}: {lines[n - 1]}" for n in numbers)


def grep(documents: dict[str, str], file: str, pattern: str, context: int = 0) -> str:
    """Matching lines with their line numbers, plus `context` lines either side, like grep -C. Mistakes come back as text so the agent can try again."""
    if file not in documents:
        return f"No such file: {file}. Available: {', '.join(documents)}"
    try:
        regex = re.compile(pattern, re.IGNORECASE)
    except re.error as error:
        return f"Invalid pattern: {error}"
    lines = documents[file].splitlines()
    matches = [n for n, line in enumerate(lines, 1) if regex.search(line)]
    if context <= 0:
        return _numbered(lines, matches) or "No matches."
    groups: list[list[int]] = []
    for match in matches:
        start, end = max(match - context, 1), min(match + context, len(lines))
        if groups and start <= groups[-1][-1] + 1:
            groups[-1].extend(range(groups[-1][-1] + 1, end + 1))
        else:
            groups.append(list(range(start, end + 1)))
    return "\n--\n".join(_numbered(lines, group) for group in groups) or "No matches."


def read_file(documents: dict[str, str], file: str, start_line: int = 1, end_line: int | None = None) -> str:
    """The whole file, or an inclusive range of lines, with line numbers."""
    if file not in documents:
        return f"No such file: {file}. Available: {', '.join(documents)}"
    lines = documents[file].splitlines()
    last = len(lines) if end_line is None else min(end_line, len(lines))
    return _numbered(lines, range(max(start_line, 1), last + 1)) or f"No lines in that range. {file} has {len(lines)}."
