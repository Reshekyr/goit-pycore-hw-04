"""
Task 3: Directory tree visualizer with color output.
Usage:
    python task3_tree.py /path/to/dir
"""
from __future__ import annotations
import argparse
from pathlib import Path
from colorama import init, Fore, Style

def iter_entries(path: Path):
    # Sort: directories first, then files; both alphabetically
    dirs = sorted([p for p in path.iterdir() if p.is_dir()], key=lambda p: p.name.lower())
    files = sorted([p for p in path.iterdir() if p.is_file()], key=lambda p: p.name.lower())
    for e in dirs + files:
        yield e

def print_tree(path: Path, prefix: str = "") -> None:
    entries = list(iter_entries(path))
    for i, entry in enumerate(entries):
        connector = "└── " if i == len(entries) - 1 else "├── "
        if entry.is_dir():
            print(prefix + connector + Fore.CYAN + entry.name + "/" + Style.RESET_ALL)
            extension = "    " if i == len(entries) - 1 else "│   "
            print_tree(entry, prefix + extension)
        else:
            print(prefix + connector + Fore.WHITE + entry.name + Style.RESET_ALL)

def main():
    parser = argparse.ArgumentParser(description="Visualize a directory tree with colors.")
    parser.add_argument("path", type=str, help="Path to a directory to visualize")
    args = parser.parse_args()

    path = Path(args.path).expanduser().resolve()
    init(autoreset=True)  # init colorama

    if not path.exists():
        print(f"Error: path does not exist: {path}")
        raise SystemExit(1)
    if not path.is_dir():
        print(f"Error: path is not a directory: {path}")
        raise SystemExit(1)

    print(Fore.YELLOW + f"{path.name}" + Style.RESET_ALL)
    print_tree(path)

if __name__ == "__main__":
    main()