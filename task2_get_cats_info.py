"""
Task 2: get_cats_info(path)
Reads a UTF-8 text file with lines like "id,name,age"
and returns a list of dicts: {"id": ..., "name": ..., "age": ...}
"""
from __future__ import annotations
from pathlib import Path
from typing import List, Dict

def get_cats_info(path: str | Path) -> List[Dict[str, str]]:
    p = Path(path)
    cats: List[Dict[str, str]] = []
    try:
        with p.open("r", encoding="utf-8") as fh:
            for raw in fh:
                line = raw.strip()
                if not line:
                    continue
                try:
                    cat_id, name, age = [part.strip() for part in line.split(",", 3)][:3]
                except ValueError:
                    # Malformed line — skip
                    continue
                cats.append({"id": cat_id, "name": name, "age": age})
    except FileNotFoundError:
        # Graceful fallback: return empty list
        return []
    return cats

if __name__ == "__main__":
    print(get_cats_info('data/cats.txt'))