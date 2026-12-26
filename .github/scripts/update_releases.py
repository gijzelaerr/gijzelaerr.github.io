"""Set the version and date of each project in a releases file to its latest release tag on GitHub.

Usage: update_releases.py _data/releases.json
To follow another project, add an entry with "name", "repo" and "text" to that file.
Ports of the same library share one line in the list: give them the same "family",
and a "language" instead of a "text". Projects without a release are skipped by the list.
"""

import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RELEASE_TAG = re.compile(r"v?(\d+(?:\.\d+)+)")


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True, timeout=120).stdout


def latest(repo):
    """Return the tag, version and date of the highest release tag, or None."""
    url = f"https://github.com/{repo}"
    refs = [line.split("refs/tags/")[1] for line in git("ls-remote", "--tags", "--refs", url).splitlines()]
    tags = [tag for tag in refs if RELEASE_TAG.fullmatch(tag)]
    if not tags:
        return None
    version = {tag: RELEASE_TAG.fullmatch(tag)[1] for tag in tags}
    tag = max(tags, key=lambda t: [int(n) for n in version[t].split(".")])
    with tempfile.TemporaryDirectory() as clone:
        git("init", "--quiet", "--bare", clone)
        git("-C", clone, "fetch", "--quiet", "--depth=1", "--filter=tree:0", url, f"refs/tags/{tag}:refs/tags/{tag}")
        date = git("-C", clone, "for-each-ref", "--format=%(creatordate:format:%Y-%m-%d)", f"refs/tags/{tag}")
    return {"tag": tag, "version": version[tag], "date": date.strip()}


def main():
    path = Path(sys.argv[1])
    projects = json.loads(path.read_text(encoding="utf-8"))
    with ThreadPoolExecutor(4) as pool:
        for project, release in zip(projects, pool.map(latest, [p["repo"] for p in projects])):
            project.update(release or {})
            print(project["name"], project.get("version", "no release yet"), project.get("date", ""))
    path.write_text(json.dumps(projects, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
