import os
from pathlib import Path
import pyperclip

def build_tree(root_path, files):
    """Build a tree-like structure string."""
    root = Path(root_path)
    tree = "Selected Files Directory Structure:\n\n"
    tree += "└── ./\n"

    for file in files:
        relative = Path(file).relative_to(root)
        parts = relative.parts

        prefix = "    "
        for i, part in enumerate(parts):
            connector = "└── " if i == len(parts) - 1 else "├── "
            tree += prefix + connector + part + "\n"
            prefix += "    "

    return tree


def collect_files(root_path, extension):
    """Collect all files with given extension."""
    matched_files = []
    for dirpath, _, filenames in os.walk(root_path):
        for f in filenames:
            if f.endswith(extension):
                matched_files.append(os.path.join(dirpath, f))
    return sorted(matched_files)


def format_output(root_path, extension):
    files = collect_files(root_path, extension)

    if not files:
        return f"No files with extension {extension} found."

    output = ""

    # Tree
    output += build_tree(root_path, files)
    output += "\n\n"

    # File contents
    for file in files:
        relative_path = Path(file).relative_to(root_path)
        output += f"--- {relative_path} ---\n\n"

        try:
            with open(file, "r", encoding="utf-8") as f:
                content = f.read()
        except Exception as e:
            content = f"[ERROR READING FILE: {e}]"

        output += content + "\n\n"

    return output


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Repo to prompt tool")
    parser.add_argument("path", help="Path to the repo/folder")
    parser.add_argument("extension", help="File extension (e.g. .py, .typ)")

    args = parser.parse_args()

    result = format_output(args.path, args.extension)

    # Print dans le terminal
    print(result)

    # Copier automatiquement dans le presse-papier
    pyperclip.copy(result)
    print("Copied to clipboard")