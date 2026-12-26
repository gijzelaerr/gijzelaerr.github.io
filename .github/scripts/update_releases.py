"""Set the version and date of each project in a releases file to its latest PyPI release.

Usage: update_releases.py _data/releases.json
To follow another project, add an entry with "pypi", "text" and "url" to that file.
"""

import json
import sys
from pathlib import Path
from urllib.request import urlopen


def latest(name):
    """Return the version and upload date of the latest stable release."""
    with urlopen(f"https://pypi.org/pypi/{name}/json", timeout=30) as response:
        data = json.load(response)
    uploaded = min(f["upload_time"] for f in data["urls"])
    return data["info"]["version"], uploaded[:10]


def main():
    path = Path(sys.argv[1])
    projects = json.loads(path.read_text(encoding="utf-8"))
    for project in projects:
        project["version"], project["date"] = latest(project["pypi"])
        print(project["pypi"], project["version"], project["date"])
    path.write_text(json.dumps(projects, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
