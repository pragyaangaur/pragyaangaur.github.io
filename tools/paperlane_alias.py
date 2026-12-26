"""Install only the legacy Paperlane subtree from a matching public release."""

from pathlib import Path
import sys
from zipfile import ZipFile


def install(bundle, revision):
    target = Path("_site/Paperlane")
    target.mkdir()
    with ZipFile(bundle) as archive:
        if archive.read("commit.txt").decode().strip() != revision:
            raise ValueError("Paperlane release mismatch")
        for entry in archive.infolist():
            name = entry.filename
            if name.startswith("/") or ".." in name.split("/") or "\\" in name:
                raise ValueError("Unexpected path in Paperlane release")
        archive.extractall(target)
    for name in ("index.html", "lean/papers.json", "lean/hexagon-papers.json", "feed.xml"):
        if not (target / name).stat().st_size:
            raise ValueError(f"Empty file: {name}")


if __name__ == "__main__":
    install(*sys.argv[1:])
