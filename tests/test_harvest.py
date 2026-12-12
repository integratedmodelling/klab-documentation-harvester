import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import harvest


def put(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def git(repo, *args):
    return subprocess.check_output(
        ["git", "-c", "user.name=Harvester test", "-c", "user.email=test@example.invalid",
         "-C", str(repo), *args], text=True, encoding="utf-8"
    ).strip()


class HarvestTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.workspace = Path(temp.name).resolve()
        self.site = self.workspace / "klab-handbook"
        self.state = self.site / ".harvest"
        self.messages = io.StringIO()
        capture = contextlib.redirect_stdout(self.messages)
        capture.__enter__()
        self.addCleanup(capture.__exit__, None, None, None)

    def repo(self, name, files):
        repo = self.workspace / name
        repo.mkdir()
        git(repo, "init", "-q", "-b", "main")
        for path, content in files.items():
            put(repo / path, content)
        git(repo, "add", ".")
        git(repo, "commit", "-qm", "Documentation")
        return repo

    def scan(self):
        harvest.scan(self.site, self.workspace)
        return json.loads((self.state / "pending.json").read_text(encoding="utf-8"))

    def policy(self):
        return yaml.safe_load((self.site / "harvest.yml").read_text(encoding="utf-8"))

    def configure(self, config):
        put(self.site / "harvest.yml", yaml.safe_dump(config, sort_keys=False))

    def test_twin_topologies_are_portable_and_survive_editorial_changes(self):
        harvest.init_site(self.site)
        nav = yaml.safe_load((self.site / "mkdocs.yml").read_text(encoding="utf-8"))["nav"]
        chapter = next(item["Digital twins"] for item in nav if "Digital twins" in item)
        path = "digital-twins/topologies.md"
        self.assertIn({"Configurations and topologies": path}, chapter)
        docs = self.site / "docs"
        page = docs / path
        article = page.read_text(encoding="utf-8")
        for example in ('"hierarchical": true', "connectReadOnlyOn", "watchComposition"):
            self.assertIn(example, article)
        figures = re.findall(r"!\[([^\]]+)\]\(\.\./media/twins/([\w-]+\.svg)\)", article)
        self.assertEqual({name for _, name in figures},
                         {"shared.svg", "independent.svg", "hierarchy.svg", "federation.svg", "regions.svg"})
        for alt, name in figures:
            self.assertTrue(alt.strip())
            root = ET.parse(docs / "media" / "twins" / name).getroot()
            self.assertTrue(root.findtext("{*}title"))
            self.assertTrue(root.findtext("{*}desc"))
            self.assertIn("viewBox", root.attrib)
        for ref in ("digital-twins/index.md", "developers/java.md", "reference/services/runtime/index.md"):
            self.assertIn("topologies.md", (docs / ref).read_text(encoding="utf-8"))
        edited = article + "\nLocal example.\n"
        put(page, edited)
        harvest.init_site(self.site)
        self.assertEqual(edited, page.read_text(encoding="utf-8"))

    def test_discovery_and_policy_change(self):
        harvest.init_site(self.site)
        service = self.repo("klab-services", {"README.md": "# Overview", "docs/AGENTS.md": "# k.Actors",
                            "AGENTS.md": "# Contributor notes", "python-client/README.md": "# Draft",
                            "target/report.md": "generated", "api/Scope.java": "interface Scope {}"})
        put(service / "docs/new note.md", "Working-tree addition")
        names = ["klab-ide", "klab.authority.taxa", "klab.component.field", "klab-languages", "field-notes"]
        for name in names + ["klab-docsite", "klab-docs", "klab-documentation-harvester"]:
            self.repo(name, {"README.md": name})
        grammar = "org.integratedmodelling.languages.kim/src/org/integratedmodelling/languages/Kim.xtext"
        put(self.workspace / "klab-languages" / grammar, "grammar example.Kim")
        config = self.policy()
        config["sources"]["projects"].extend(["field-notes", "klab-doc*"])
        config["sources"]["evidence"]["klab-services"] = ["api/Scope.java"]
        self.configure(config)
        snapshot = self.scan()["snapshot"]
        self.assertEqual(set(snapshot["sources"]), {"klab-services", *names})
        self.assertIn(grammar, snapshot["sources"]["klab-languages"]["files"])
        self.assertEqual(set(snapshot["sources"]["klab-services"]["files"]),
                         {"README.md", "docs/AGENTS.md", "docs/new note.md", "api/Scope.java"})
        harvest.accept(self.site)
        first = (self.state / "inventory.json").read_bytes()
        self.assertEqual(self.scan()["snapshot"], snapshot)
        harvest.accept(self.site)
        self.assertEqual((self.state / "inventory.json").read_bytes(), first)

        config["editorial"]["priorities"].insert(0, "Prioritize field scientists.")
        self.configure(config)
        updated = self.scan()["snapshot"]
        self.assertNotEqual(updated["editorial_sha256"], snapshot["editorial_sha256"])
        self.assertEqual(updated["sources"], snapshot["sources"])

    def test_missing_checkout_retains_evidence_and_real_deletion_is_reported(self):
        harvest.init_site(self.site)
        repo = self.repo("klab-services", {"README.md": "Before", "docs/old.md": "Retired"})
        authority = self.repo("klab.authority.flora", {"README.md": "A provider"})
        self.scan()
        harvest.accept(self.site)
        baseline = (self.state / "inventory.json").read_bytes()
        authority.rename(self.workspace / "unmounted")
        put(repo / "README.md", "After")
        (repo / "docs/old.md").unlink()
        put(repo / "docs/new.md", "New")
        pending = self.scan()
        self.assertEqual((self.state / "inventory.json").read_bytes(), baseline)
        old = json.loads(baseline)["sources"]
        new = pending["snapshot"]["sources"]
        self.assertEqual(new["klab.authority.flora"], old["klab.authority.flora"])
        self.assertNotEqual(new["klab-services"]["files"]["README.md"], old["klab-services"]["files"]["README.md"])
        self.assertEqual(set(new["klab-services"]["files"]), {"README.md", "docs/new.md"})
        self.assertTrue(pending["unavailable"])
        self.assertIn("- klab-services/docs/old.md", self.messages.getvalue())

    def test_maintained_site_and_custom_configs_survive_adoption(self):
        for filename in ("mkdocs.yml", "mkdocs.yaml", "config/edition.yml"):
            with self.subTest(filename=filename):
                site = self.site / filename.replace("/", "-")
                files = {filename: "site_name: Museum\ndocs_dir: pages\nnav: [catalogue.md]\n",
                         "pages/catalogue.md": "# Hand-edited catalogue\n", "theme/overrides.css": "h1{color:navy}"}
                for name, value in files.items():
                    put(site / name, value)
                custom = filename if "/" in filename else None
                harvest.init_site(site, custom)
                put(site / "harvest.yml", "# Maintainer's own policy\n")
                harvest.init_site(site, custom)
                for name, value in files.items():
                    self.assertEqual((site / name).read_text(encoding="utf-8"), value)
                self.assertEqual((site / "harvest.yml").read_text(encoding="utf-8"), "# Maintainer's own policy\n")
                self.assertFalse((site / "docs/index.md").exists())

    def test_integrated_python_uses_target_objects_and_validates_landing(self):
        harvest.init_site(self.site)
        repo = self.repo("klab-services", {"README.md": "# Services", "python-client/README.md": "Scaffold"})
        git(repo, "switch", "-qc", "integration")
        put(repo / "python-client/README.md", "Integrated client")
        put(repo / "python-client/pyproject.toml", '[project]\nname="example"\n')
        put(repo / "python-client/example.py", "print('integrated')\n")
        put(repo / "docs/PYTHON_CLIENT_ACCEPTANCE_MAP.md", "Acceptance evidence")
        git(repo, "add", ".")
        git(repo, "commit", "-qm", "Land client")
        landing = git(repo, "rev-parse", "HEAD")
        git(repo, "update-ref", "refs/remotes/origin/feat/python-final-candidate-acceptance", landing)
        git(repo, "switch", "-q", "main")
        before_status = git(repo, "status", "--porcelain")
        config = self.policy()
        config["python"].update(mode="deferred", integration_commit=None)
        self.configure(config)
        harvest.inspect_python(self.site, self.workspace)
        self.assertIn(landing, self.messages.getvalue())
        self.assertIn("docs/PYTHON_CLIENT_ACCEPTANCE_MAP.md", self.messages.getvalue())
        self.assertFalse((self.site / ".harvest").exists())
        self.assertNotIn("@python", self.scan()["snapshot"]["sources"])
        config = self.policy()
        config["python"]["mode"] = "integrated"
        self.configure(config)
        awaiting_landing = self.scan()
        self.assertNotIn("@python", awaiting_landing["snapshot"]["sources"])
        self.assertTrue(any("full SHA" in gap for gap in awaiting_landing["unavailable"]))
        config["python"].update(mode="integrated", integration_commit=landing, target_ref="refs/heads/integration")
        self.configure(config)
        config["python"]["source_ref"] = "refs/heads/absent-candidate"
        self.configure(config)
        harvest.inspect_python(self.site, self.workspace)
        self.assertIn("refs/heads/integration at " + landing, self.messages.getvalue())
        receipt = self.scan()["snapshot"]["sources"]["@python"]
        self.assertEqual(receipt["commit"], landing)
        path = "python-client/README.md"
        self.assertEqual(receipt["files"][path], git(repo, "rev-parse", f"{landing}:{path}"))
        self.assertEqual(set(receipt["files"]), {path, "python-client/example.py", "python-client/pyproject.toml",
                                               "docs/PYTHON_CLIENT_ACCEPTANCE_MAP.md"})
        self.assertEqual((repo / path).read_text(encoding="utf-8"), "Scaffold")
        self.assertEqual(git(repo, "branch", "--show-current"), "main")
        self.assertEqual(git(repo, "status", "--porcelain"), before_status)
        harvest.accept(self.site)
        config["python"]["target_ref"] = "refs/heads/main"
        self.configure(config)
        blocked = self.scan()
        self.assertEqual(blocked["snapshot"]["sources"]["@python"], receipt)
        self.assertTrue(any("cannot verify landing commit" in gap for gap in blocked["unavailable"]))

    def test_stale_review_and_retired_destination(self):
        harvest.init_site(self.site)
        self.repo("klab-services", {"README.md": "# Services"})
        self.scan()
        newer = {"version": 1, "sources": {}, "editorial_sha256": "newer-edition"}
        harvest.write_json(self.state / "inventory.json", newer)
        with self.assertRaisesRegex(ValueError, "baseline changed"):
            harvest.accept(self.site)
        self.assertEqual(harvest.reviewed(self.state), newer)
        for name in ("klab-docsite", "klab-docs"):
            path = self.workspace / name
            result = subprocess.run([sys.executable, harvest.__file__, "init", "--site", str(path)], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
