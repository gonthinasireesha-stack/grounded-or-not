"""Check whether each answer claim has a matching passage in a reference."""

import argparse
import json
import re
from pathlib import Path


EXAMPLES_PATH = Path(__file__).with_name("examples.json")
LIST_PREFIX = re.compile(r"^\s*(?:[-*•]|\d+[.)])\s+")
SENTENCE_BOUNDARY = re.compile(
    r"(?<=[.!?])(?!(?<=\b[A-Za-z]\.[A-Za-z]\.)\s+[a-z])\s+"
)


def passages(text):
    """Yield the original wording of each sentence or list item."""
    for line in text.splitlines():
        line = LIST_PREFIX.sub("", line).strip()
        yield from (part for part in SENTENCE_BOUNDARY.split(line) if part)


def match_key(passage):
    """Ignore case, repeated whitespace, and a final statement period."""
    return " ".join(passage.removesuffix(".").lower().split())


def check(reference, answer):
    """Return verdicts in answer order with the first exact quote for each match."""
    evidence_by_key = {}
    for quote in passages(reference):
        if not quote.endswith("?"):
            evidence_by_key.setdefault(match_key(quote), quote)

    results = []
    for claim in passages(answer):
        if claim.endswith("?"):
            continue
        key = match_key(claim)
        if not key:
            continue
        quote = evidence_by_key.get(key)
        results.append({
            "claim": claim,
            "status": "supported" if quote is not None else "unsupported",
            "evidence": quote if quote is not None else "no evidence found",
        })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", nargs="?", type=Path, help="reference text file")
    parser.add_argument("answer", nargs="?", type=Path, help="AI answer text file")
    args = parser.parse_args()
    if (args.reference is None) != (args.answer is None):
        parser.error("provide both a reference file and an answer file, or neither")

    try:
        if args.reference is None:
            examples = json.loads(EXAMPLES_PATH.read_text(encoding="utf-8-sig"))
            output = [
                {"name": case["name"], "claims": check(case["reference"], case["answer"])}
                for case in examples
            ]
        else:
            reference = args.reference.read_text(encoding="utf-8-sig")
            answer = args.answer.read_text(encoding="utf-8-sig")
            output = check(reference, answer)
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Could not read the input: {error}\n")

    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
