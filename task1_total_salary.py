from __future__ import annotations
from pathlib import Path
from typing import Tuple

def total_salary(path: str | Path) -> Tuple[int, float]:
    p = Path(path)
    total = 0
    count = 0
    try:
        with p.open("r", encoding="utf-8") as fh:
            for raw in fh:
                line = raw.strip()
                if not line:
                    continue  # skip blanks
                # Expect exactly "name,salary"
                try:
                    name, salary_str = line.split(",", 1)
                    salary = int(salary_str)
                except ValueError:
                    # Malformed line — ignore it
                    continue
                total += salary
                count += 1
    except FileNotFoundError:
        # File missing — graceful fallback
        return 0, 0.0

    avg = (total / count) if count else 0.0
    return total, avg

if __name__ == "__main__":
    # Demo with provided sample
    sample_path = Path(__file__).with_name("sample_salary.txt")
    sample_path.write_text("Alex Korp,3000\nNikita Borisenko,2000\nSitarama Raju,1000\n", encoding="utf-8")
    total, average = total_salary(sample_path)
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")