#!/usr/bin/env python3
"""QC for the DOSDP pattern data TSVs, run as part of `make test`.

Fails if
- a defined_class ID appears in more than one row, within one TSV or across TSVs
  (dosdp emits both rows, so a repeated ID with different fillers silently gets
  two equivalence axioms; see #470);
- a defined_class ID is also a named term or relation in the edit file (two
  entities on one ID, which git cannot see because they sit in different
  files; see #463). Stanzas without a `name:` are stubs for pattern terms and
  are skipped;
- a pattern variable declared under `vars:` has no column in the pattern's TSV
  (dosdp only warns and drops every axiom and annotation that uses the variable,
  leaving label-only classes; see #474).

Usage: check_pattern_tsvs.py <dosdp-patterns dir> <pattern data dir> <edit file, obo format>
"""
import csv
import sys
from collections import defaultdict
from pathlib import Path

import yaml


def named_terms(edit_file: Path):
    """Yield (id, line number of the id) for every stanza that has a name: tag."""
    term_id, id_line = None, 0
    with edit_file.open(encoding="utf-8") as f:
        for lineno, line in enumerate(f, start=1):
            if line.startswith("id:"):
                term_id, id_line = line.split()[1], lineno
            elif term_id and line.startswith("name:"):
                yield term_id, id_line
                term_id = None


def main(pattern_dir: Path, data_dir: Path, edit_file: Path) -> int:
    errors = []
    seen = defaultdict(list)

    for term_id, lineno in named_terms(edit_file):
        seen[term_id].append(f"{edit_file.name}:{lineno}")

    for tsv in sorted(data_dir.glob("*.tsv")):
        with tsv.open(newline="", encoding="utf-8") as f:
            reader = csv.reader(f, delimiter="\t")
            header = next(reader, [])
            if "defined_class" not in header:
                errors.append(f"{tsv.name}: no defined_class column")
                continue
            col = header.index("defined_class")
            for lineno, row in enumerate(reader, start=2):
                if len(row) > col and row[col].strip():
                    seen[row[col].strip()].append(f"{tsv.name}:{lineno}")

        yml = pattern_dir / f"{tsv.stem}.yaml"
        if not yml.exists():
            errors.append(f"{tsv.name}: no pattern file {yml.name}")
            continue
        pattern = yaml.safe_load(yml.read_text(encoding="utf-8")) or {}
        for var in (pattern.get("vars") or {}):
            if var not in header:
                errors.append(f"{tsv.name}: no column for pattern variable '{var}' declared in {yml.name}")

    for cls, places in sorted(seen.items()):
        if len(places) > 1:
            errors.append(f"{cls} defined more than once: {', '.join(places)}")

    for e in errors:
        print(f"ERROR {e}")
    print(f"check_pattern_tsvs: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(*map(Path, sys.argv[1:4])))
