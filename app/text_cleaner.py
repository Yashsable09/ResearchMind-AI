import re
from collections import Counter


def make_key(line):
    return re.sub(r"\d+", "#", line.strip())


def find_repeated_lines(pages):
    counts = Counter()

    for page in pages:
        lines = page["text"].splitlines()
        counts.update({make_key(line) for line in lines[:3] + lines[-3:]})

    limit = max(3, len(pages) * 0.3)
    return {key for key, count in counts.items() if key and count >= limit}


def clean_pages(pages):
    repeated = find_repeated_lines(pages)
    cleaned = []

    for page in pages:
        lines = page["text"].splitlines()
        kept = []

        for index, line in enumerate(lines):
            at_edge = index < 3 or index >= len(lines) - 3
            if at_edge and make_key(line) in repeated:
                continue
            kept.append(line.strip())

        text = "\n".join(kept)
        text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
        text = " ".join(text.split())
        cleaned.append({"page": page["page"], "text": text})

    return cleaned