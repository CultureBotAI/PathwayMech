"""Package the published project root and Pages tree from one Git revision."""

import argparse
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from pathwaymech.saved_maps import stage, staging_destination
from pathwaymech.staged_map_routes import export_pages_files

# Measured shared site and headroom in docs/STAGE_SAVED_MAPS.md.
MAX_FILES = 450
MAX_BYTES = 220_000_000


def check_budget(site: Path) -> None:
    files = [p for p in site.rglob("*") if p.is_file()]
    size = sum(p.stat().st_size for p in files)
    usage = f"{len(files)}/{MAX_FILES} files, {size}/{MAX_BYTES} bytes"
    if len(files) > MAX_FILES or size > MAX_BYTES:
        raise ValueError(f"Pages budget exceeded ({usage})")
    print(f"Pages budget OK ({usage})")


def package(repo: Path, revision: str, output: Path, claw: Path | None = None):
    git = ["git", "-C", str(repo)]
    repo = Path(subprocess.check_output([*git, "rev-parse", "--show-toplevel"], text=True).strip())
    commit = subprocess.check_output(
        [*git, "rev-parse", "--verify", "--end-of-options", revision + "^{commit}"], text=True
    ).strip()
    roots = ["index.html"]
    if subprocess.check_output([*git, "ls-tree", "--name-only", commit, "--", "404.html"]):
        roots.append("404.html")
    output = staging_destination(repo, output)
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temp:
        work = Path(temp)
        if claw is None:
            site = work / "site"
            site.mkdir()
            export_pages_files(repo, commit, site, *roots, "pages")
        else:
            bundle = work / "bundle"
            stage(repo, commit, bundle, route_viewer=claw, viewport=True)
            site = bundle / "PathwayMech"
            export_pages_files(repo, commit, site, *roots)
        for name in ("index.html", "pages/index.html"):
            entrypoint = site / name
            if not entrypoint.is_file() or entrypoint.stat().st_size == 0:
                raise ValueError(f"A Pages release must include a nonempty {name}")
        check_budget(site)
        site.rename(output)
    return commit


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--revision", default="HEAD", help="PathwayMech commit to package")
    parser.add_argument("--out", type=Path, required=True, help="New site artifact directory")
    parser.add_argument(
        "--shared-with-claw",
        type=Path,
        metavar="CHECKOUT",
        help="Install the pinned shared viewer on both map URLs",
    )
    args = parser.parse_args(argv)
    try:
        commit = package(args.repo, args.revision, args.out, args.shared_with_claw)
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        IndexError,
        subprocess.CalledProcessError,
    ) as err:
        parser.exit(1, f"Cannot package Pages: {err}\n")
    renderer = "shared" if args.shared_with_claw else "native"
    print(f"Packaged {renderer} maps from {commit} at {args.out}")
