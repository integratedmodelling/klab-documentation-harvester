"""Prepare a handbook and compare source documents to its last reviewed inventory."""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
from fnmatch import fnmatchcase
from pathlib import Path, PurePosixPath

import yaml


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
RETIRED = {"klab-docsite", "klab-docs"}
PYTHON_SOURCE = "@python"


class Unavailable(Exception):
    """The source could not be inspected. Retain its last reviewed evidence."""


def any_match(value, patterns):
    return any(fnmatchcase(value, pattern) for pattern in patterns)


def strings(value, label):
    if not isinstance(value, list) or not all(isinstance(s, str) and s for s in value):
        raise ValueError(f"{label} must be a YAML list of non-empty strings")
    return value


def load_config(site):
    config = yaml.safe_load((site / "harvest.yml").read_text(encoding="utf-8"))
    editorial = config["editorial"]
    if not isinstance(editorial, dict):
        raise ValueError("editorial must be a YAML mapping of handbook directions")
    sources, python = config["sources"], config["python"]
    for key in ("projects", "documents", "exclude_projects", "exclude_paths", "exclude_directories"):
        strings(sources[key], f"sources.{key}")
    if not sources["projects"] or not sources["documents"]:
        raise ValueError("Configure at least one source project and document pattern")
    if not isinstance(sources["evidence"], dict):
        raise ValueError("sources.evidence must map project names to path patterns")
    for project, patterns in sources["evidence"].items():
        strings(patterns, f"sources.evidence.{project}")
    strings(python["evidence"], "python.evidence")
    strings(python.get("related_documents", []), "python.related_documents")
    if python["mode"] not in ("deferred", "integrated"):
        raise ValueError("python.mode must be deferred or integrated")
    project = python["project"]
    if not isinstance(project, str) or not project or project in (".", "..") or re.search(r"[/\\:]", project):
        raise ValueError("python.project must name a sibling checkout")
    if project.casefold() in RETIRED:
        raise ValueError("The configured Python repository is retired")
    directory = PurePosixPath(python["directory"])
    if directory.is_absolute() or ".." in directory.parts or re.search(r"[\\:]", python["directory"]):
        raise ValueError("python.directory must be a repository-relative path using forward slashes")
    python["directory"] = str(directory)
    return editorial, sources, python


def init_site(site, config_file=None):
    config = site / "harvest.yml"
    existing = any((site / name).is_file() for name in ("mkdocs.yml", "mkdocs.yaml"))
    if config_file is not None:
        selected_config = (site / config_file).resolve()
        if not selected_config.is_relative_to(site) or not selected_config.is_file():
            raise ValueError(f"Expected an existing MkDocs configuration inside the site at {selected_config}")
        existing = True
    starter = ASSETS / "site"
    entries = [] if existing else sorted(p for p in starter.rglob("*") if p.is_file())
    # Write mkdocs.yml last so an interrupted first initialization can be retried.
    entries.sort(key=lambda p: p.name == "mkdocs.yml")
    copies = [(p, site / p.relative_to(starter)) for p in entries]
    if not config.exists():
        copies.insert(0, (ASSETS / "harvest.yml", config))
    for source, dest in copies:
        if dest.exists() and dest.name != ".gitignore" and dest.read_bytes() != source.read_bytes():
            raise ValueError(f"Existing file at {dest} conflicts with the starter")
    for source, dest in copies:
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            with source.open("rb") as reader, dest.open("xb") as writer:
                shutil.copyfileobj(reader, writer)
    print(f"{'Maintained MkDocs project' if existing else 'Initialized handbook'} at {site}")


def git(repo, *args):
    run = subprocess.run(["git", "-C", str(repo), *args], capture_output=True)
    if run.returncode:
        detail = run.stderr.decode("utf-8", "replace").strip()
        raise Unavailable(detail or f"git {args[0]} returned {run.returncode}")
    return run.stdout


def python_path(path, python):
    directory = python["directory"]
    return (directory == "." or path == directory or path.startswith(directory + "/")
            or any_match(path, python.get("related_documents", [])))


def selected(path, sources, includes):
    return (
        any_match(path, includes)
        and not any_match(path, sources["exclude_paths"])
        and not set(path.split("/")[:-1]).intersection(sources["exclude_directories"])
    )


def digest_file(path):
    checksum = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            checksum.update(chunk)
    return checksum.hexdigest()


def worktree(repo, sources, python, site):
    includes = sources["documents"] + sources["evidence"].get(repo.name, [])
    names = git(repo, "ls-files", "-t", "-z", "--cached", "--others", "--exclude-standard")
    files = {}
    for entry in names.decode("utf-8").split("\0"):
        if not entry:
            continue
        flag, path = entry.split(" ", 1)
        if not selected(path, sources, includes):
            continue
        if repo.name == python["project"] and python_path(path, python):
            continue
        file = repo / path
        if flag == "S" and not file.exists():
            raise Unavailable(f"sparse checkout omits {path}")
        resolved = file.resolve()
        if (not file.is_symlink() and file.is_file() and resolved.is_relative_to(repo)
                and not resolved.is_relative_to(site)):
            files[path] = digest_file(file)
    return {"kind": "worktree-sha256", "files": files}


def commit_at(repo, ref):
    return git(repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()


def python_files(repo, commit, sources, python):
    tree = git(repo, "ls-tree", "-r", "-z", commit)
    files = {}
    includes = sources["documents"] + python["evidence"] + python.get("related_documents", [])
    for entry in tree.split(b"\0"):
        if not entry:
            continue
        header, name = entry.split(b"\t", 1)
        mode, kind, oid = header.split()
        path = name.decode("utf-8")
        if kind == b"blob" and mode != b"120000" and python_path(path, python) and selected(path, sources, includes):
            files[path] = oid.decode()
    if not files:
        raise Unavailable(f"no matching Python evidence in {commit} at {python['directory']}")
    return files


def inspect_python(site, workspace):
    _, sources, python = load_config(site)
    repo = workspace / python["project"]
    if python["mode"] == "integrated":
        receipt = integrated_python(repo, sources, python)
        ref, commit, files = receipt["ref"], receipt["commit"], receipt["files"]
    else:
        ref = python["source_ref"]
        commit = commit_at(repo, ref)
        files = python_files(repo, commit, sources, python)
    print(f"{repo.name} {ref} at {commit}")
    for path in sorted(files):
        if any_match(path, sources["documents"] + python.get("related_documents", [])):
            print(path)
    print(f"{len(files)} documentation and supporting files at the configured revision.")


def integrated_python(repo, sources, python):
    landing = python.get("integration_commit")
    if not isinstance(landing, str) or not re.fullmatch(r"[a-fA-F0-9]{40}|[a-fA-F0-9]{64}", landing):
        raise Unavailable("integrated Python requires the full SHA of its landing commit")
    ref = python["target_ref"]
    commit = commit_at(repo, ref)
    try:
        git(repo, "merge-base", "--is-ancestor", landing, commit)
    except Unavailable as exc:
        raise Unavailable(f"cannot verify landing commit {landing} in {ref} ({exc})") from exc
    files = python_files(repo, commit, sources, python)
    return {"kind": "git-blob", "project": repo.name, "directory": python["directory"], "ref": ref,
            "landing": landing, "commit": commit, "files": files}


def encoded(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")


def write_json(path, value):
    data = encoded(value)
    if path.exists() and path.read_bytes() == data:
        return
    temp = tempfile.NamedTemporaryFile(dir=path.parent, delete=False)
    temp_path = Path(temp.name)
    try:
        with temp:
            temp.write(data)
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)


def reviewed(state):
    path = state / "inventory.json"
    if not path.exists():
        return {"version": 1, "sources": {}}
    snapshot = json.loads(path.read_text(encoding="utf-8"))
    if snapshot.get("version") != 1 or not isinstance(snapshot.get("sources"), dict):
        raise ValueError(f"Unrecognized inventory format in {path}")
    return snapshot


def fingerprint(snapshot):
    return hashlib.sha256(encoded(snapshot)).hexdigest()


def scan(site, workspace):
    if workspace.is_relative_to(site):
        raise ValueError("Choose a handbook directory separate from the source workspace")
    editorial, sources, python = load_config(site)
    state = site / ".harvest"
    baseline = reviewed(state)
    old = baseline["sources"]
    found, gaps = {}, []
    blocked = RETIRED | {"klab-documentation-harvester"}

    def enabled(name):
        return (name.casefold() not in blocked
                and any_match(name, sources["projects"]) and not any_match(name, sources["exclude_projects"]))

    matches = [p for p in workspace.iterdir() if any_match(p.name, sources["projects"]) and p.is_dir()]
    repos = {p.name: p for p in matches if enabled(p.name)
             and p.resolve() not in (site, ROOT) and p.resolve().name.casefold() not in blocked}
    for pattern in sources["projects"]:
        if enabled(pattern) and not any(fnmatchcase(p.name, pattern) for p in matches):
            gaps.append(f"no selected checkout matches {pattern}")

    def inspect(name, repo, read):
        try:
            if not (repo / ".git").exists():
                raise Unavailable(f"Git checkout missing at {repo.name}")
            found[name] = read()
        except (Unavailable, OSError) as exc:
            gaps.append(f"{name}: {exc}")

    for name in sorted(repos):
        repo = repos[name].resolve()
        inspect(name, repo, lambda: worktree(repo, sources, python, site))
    python_enabled = python["mode"] == "integrated" and not any_match(python["project"], sources["exclude_projects"])
    if python_enabled:
        repo = workspace / python["project"]
        inspect(PYTHON_SOURCE, repo, lambda: integrated_python(repo, sources, python))
    else:
        print("Python deferred" if python["mode"] == "deferred" else "Python source excluded")

    next_sources = dict(found)
    counts = {"+": 0, "~": 0, "-": 0}
    for name in sorted(old.keys() | found.keys()):
        if name not in found:
            selected_before = python_enabled if name == PYTHON_SOURCE else enabled(name)
            if selected_before:
                next_sources[name] = old[name]
                gaps.append(f"{name}: retained previous evidence")
            else:
                print(f"Out of scope: {name}")
            continue
        before, after = old.get(name, {}).get("files", {}), found[name]["files"]
        for path in sorted(before.keys() | after.keys()):
            if before.get(path) == after.get(path):
                continue
            mark = "+" if path not in before else "-" if path not in after else "~"
            print(f"{mark} {name}/{path}")
            counts[mark] += 1
        if name == PYTHON_SOURCE and name in old:
            # Keep the reviewed pin if only unrelated files changed on the target branch.
            if {k: v for k, v in old[name].items() if k != "commit"} == {
                    k: v for k, v in found[name].items() if k != "commit"}:
                next_sources[name] = old[name]
    for gap in gaps:
        print(f"? {gap}")
    if not found:
        raise ValueError("No accessible sources. The reviewed inventory has been preserved")
    editorial_digest = hashlib.sha256(yaml.safe_dump(editorial, sort_keys=True).encode()).hexdigest()
    if baseline.get("editorial_sha256") != editorial_digest:
        print("Review page coverage and navigation against the current editorial directions.")
    state.mkdir(exist_ok=True)
    ignore = state / ".gitignore"
    if not ignore.exists():
        ignore.write_text("/pending.json\n", encoding="utf-8")
    pending = {"based_on": fingerprint(baseline), "unavailable": gaps,
               "snapshot": {"version": 1, "editorial_sha256": editorial_digest, "sources": next_sources}}
    write_json(state / "pending.json", pending)
    print(f"{len(found)} sources read. {counts['+']} added, {counts['~']} changed, "
          f"{counts['-']} removed. {len(gaps)} coverage notices.")


def accept(site):
    state = site / ".harvest"
    pending = json.loads((state / "pending.json").read_text(encoding="utf-8"))
    current = reviewed(state)
    if current != pending["snapshot"] and fingerprint(current) != pending["based_on"]:
        raise ValueError("The reviewed baseline changed. Scan and reconcile again")
    write_json(state / "inventory.json", pending["snapshot"])
    print("Recorded the reviewed source inventory")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, help_text in (("init", "start a handbook or adopt a maintained MkDocs site"),
                            ("scan", "inventory inputs and report changes since review"),
                            ("python-source", "inspect the configured Python revision and its documentation"),
                            ("accept", "record the reconciled inventory after validation")):
        command = commands.add_parser(name, help=help_text)
        command.add_argument("--site", type=Path, required=True, help="directory of the handbook project")
        if name == "init":
            command.add_argument("--config-file", help="existing custom MkDocs config, relative to the site")
        if name in ("scan", "python-source"):
            command.add_argument("--workspace", type=Path, required=True, help="directory of sibling Git checkouts")
    args = parser.parse_args()
    site = args.site.resolve()
    if any(part.casefold() in RETIRED for part in site.parts) or site.is_relative_to(ROOT):
        parser.exit(2, f"Choose a maintained handbook destination outside the retired sites and skill: {site}\n")
    try:
        if args.command == "init":
            init_site(site, args.config_file)
        elif args.command == "scan":
            scan(site, args.workspace.resolve())
        elif args.command == "python-source":
            inspect_python(site, args.workspace.resolve())
        else:
            accept(site)
    except (OSError, ValueError, KeyError, TypeError, Unavailable, yaml.YAMLError) as exc:
        parser.exit(1, f"harvest: {exc}\n")


if __name__ == "__main__":
    main()
