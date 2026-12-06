"""Check the example research graph's citation closure."""

from pathlib import Path
import sys


def main() -> None:
    graph = Path(sys.argv[1]).read_text(encoding="utf-8")
    subjects = {
        block.partition(" a fabio:Expression")[0]: block
        for block in graph.split("\n\n")
        if block.startswith("bib:")
    }
    expected = {
        "bib:banarescu2013amr",
        "bib:lewis2020rag",
        "bib:mcp2024",
        "bib:vaswani2017attention",
    }
    if subjects.keys() != expected:
        raise AssertionError(f"Unexpected citation closure: {sorted(subjects)}")
    if "cito:cites bib:vaswani2017attention" not in subjects["bib:lewis2020rag"]:
        raise AssertionError("Missing Lewis to Vaswani citation edge")


if __name__ == "__main__":
    main()
