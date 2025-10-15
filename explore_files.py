import os

# Folders to ignore (VSCode default hidden folders)
IGNORE_FOLDERS = {".venv", "__pycache__", ".git", ".mypy_cache", "node_modules"}

def print_tree(startpath, max_depth=None, level=0, prefix=""):
    startpath = os.path.abspath(startpath)
    if max_depth is not None and level > max_depth:
        return

    # Print current folder
    indent = "│   " * level
    print(f"{prefix}{indent}├── {os.path.basename(startpath)}/")

    try:
        entries = sorted(os.listdir(startpath))
    except PermissionError:
        return

    for entry in entries:
        path = os.path.join(startpath, entry)
        if os.path.isdir(path):
            if entry not in IGNORE_FOLDERS:
                print_tree(path, max_depth, level + 1, prefix)
        else:
            if not entry.startswith("."):  # skip hidden files like .env
                print(f"{prefix}{indent}│   ├── {entry}")

# Call with project root, adjust max_depth if needed
print_tree(".", max_depth=5)
