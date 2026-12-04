
import subprocess
from pathlib import Path

def get_staged_features():
    result = subprocess.run(
        ["git", "diff", "--cached", "--numstat"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr)

    changed_files = 0
    additions = 0
    deletions = 0
    dependency_changes = 0
    python_changes = 0

    for line in result.stdout.splitlines():
        parts = line.split("\t", 2)

        if len(parts) != 3:
            continue

        added, deleted, filename = parts
        changed_files += 1

        if added.isdigit():
            additions += int(added)

        if deleted.isdigit():
            deletions += int(deleted)

        name = Path(filename).name.lower()

        if name in (
            "requirements.txt", "package.json",
            "pom.xml", "pyproject.toml"
        ):
            dependency_changes += 1

        if filename.endswith(".py"):
            python_changes += 1

    return {
        "changed_files": changed_files,
        "lines_added": additions,
        "lines_deleted": deletions,
        "dependency_changes": dependency_changes,
        "python_changes": python_changes
    }
