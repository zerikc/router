import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_lists", ROOT / "scripts/build_lists.py")
build = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build)


class CatalogTests(unittest.TestCase):
    def test_committed_outputs_match_sources(self):
        for path, content in build.render_outputs(ROOT).items():
            with self.subTest(path=path):
                self.assertEqual((ROOT / path).read_text(encoding="utf-8"), content)

    def test_legacy_urls_keep_all_non_quarantined_domains(self):
        original = json.loads((ROOT / "tests/fixtures/legacy-domains.json").read_text())
        config, _ = build.load_catalog(ROOT)
        self.assertEqual(set(original), {p for p, m in config["bundles"].items() if m["legacy"]})
        quarantined = build.quarantine_domains(ROOT)
        records = json.loads((ROOT / "quarantine/records.json").read_text())
        for record in records:
            self.assertIn(record["domain"], original[record["file"]])
        for path, domains in original.items():
            with self.subTest(path=path):
                active = build.read_domains(ROOT / path)
                self.assertEqual(set(domains) - active, set(domains) & quarantined)

    def test_quarantine_never_leaks_into_any_generated_bundle(self):
        quarantined = build.quarantine_domains(ROOT)
        for path, content in build.render_outputs(ROOT).items():
            if path.endswith(".txt"):
                with self.subTest(path=path):
                    self.assertFalse(set(content.splitlines()) & quarantined)

    def test_official_additions_reach_the_existing_files(self):
        required = {
            "01-ai.txt": {"oaistatsig.com", "cdn.openaimerge.com", "cursorapi.com", "cursorvm.com", "anysphere-binaries.s3.us-east-1.amazonaws.com", "api.jetbrains.cloud", "api.app.prod.grazie.aws.intellij.net"},
            "09-blocked-other.txt": {"signal.link", "signal.tube"},
            "10-software.txt": {"notion-custom.com"},
        }
        for path, domains in required.items():
            with self.subTest(path=path):
                self.assertTrue(domains <= build.read_domains(ROOT / path))

    def test_cdn_suffixes_without_apex_addresses_are_preserved(self):
        for path, domain in [("01-ai.txt", "oaiusercontent.com"), ("02-youtube.txt", "ytimg.com"), ("03-instagram-facebook-whatsapp.txt", "cdninstagram.com"), ("05-twitter.txt", "twimg.com")]:
            with self.subTest(domain=domain):
                self.assertIn(domain, build.read_domains(ROOT / path))

    def test_new_categories_separate_messengers_calls_and_adult(self):
        messengers = build.read_domains(ROOT / "categories/messengers.txt")
        calls = build.read_domains(ROOT / "categories/video-calls.txt")
        anime = build.read_domains(ROOT / "categories/anime.txt")
        adult = build.read_domains(ROOT / "categories/adult.txt")
        self.assertTrue({"signal.org", "viber.com", "telegram.org"} <= messengers)
        self.assertNotIn("zoom.us", messengers)
        self.assertTrue({"zoom.us", "meet.google.com"} <= calls)
        self.assertIn("adultmult.tv", adult)
        self.assertFalse(anime & adult)
        self.assertIn("notepad-plus-plus.org", build.read_domains(ROOT / "categories/dev-tools.txt"))
        self.assertIn("medium.com", build.read_domains(ROOT / "categories/social.txt"))

    def test_source_domain_parser_rejects_bad_import_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "list.txt"
            for content in ["https://example.com\n", "*.example.com\n", "example.com\nexample.com\n", " example.com\n", "example.com\n\n", "example.com"]:
                with self.subTest(content=content):
                    path.write_text(content)
                    with self.assertRaises(ValueError):
                        build.read_domains(path)

    def test_catalog_rejects_reintroduced_quarantine(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            path = root / "lists/messengers/telegram.txt"
            path.write_text("\n".join(sorted(build.read_domains(path) | {"telegram-cdn.org"})) + "\n")
            with self.assertRaisesRegex(ValueError, "карантина"):
                build.load_catalog(root)

    def test_catalog_rejects_unregistered_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "repo"
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", "__pycache__"))
            (root / "lists/forgotten.txt").write_text("example.com\n")
            with self.assertRaisesRegex(ValueError, "catalog.json"):
                build.load_catalog(root)

    def test_paths_stay_in_import_directories(self):
        for path in ["/tmp/file.txt", "lists/../file.txt", "quarantine/nxdomain.txt", "lists//file.txt"]:
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    build.safe_path(path, "lists/")


if __name__ == "__main__":
    unittest.main()
