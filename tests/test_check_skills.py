"""Regression checks for this repository's intentionally small skill validator."""

import importlib.util
from pathlib import Path
import tempfile
import unittest


REPOSITORY = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "check_skills", REPOSITORY / "scripts" / "check_skills.py"
)
VALIDATOR = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(VALIDATOR)


class SkillRepositoryChecks(unittest.TestCase):
    def setUp(self):
        self.workspace = tempfile.TemporaryDirectory(
            prefix=".skill-check-", dir=REPOSITORY
        )
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)
        self.skill = self.root / "skills" / "example-site"
        (self.skill / "references").mkdir(parents=True)
        (self.skill / "agents").mkdir()
        self.main = self.skill / "SKILL.md"
        self.frontmatter = (
            "---\nname: example-site\n"
            "description: Build and review a website.\n---\n"
        )
        self.body = "\n# Example\n\nRead [guidance](references/guide.md).\n"
        self.main.write_text(self.frontmatter + self.body, encoding="utf-8")
        (self.skill / "references" / "guide.md").write_text(
            "# Guidance\n\nUse a coherent type hierarchy.\n", encoding="utf-8"
        )
        self.agent_metadata = self.skill / "agents" / "openai.yaml"
        self.agent_metadata.write_text(
            'interface:\n  default_prompt: "Use $example-site to build a website."\n',
            encoding="utf-8",
        )
        self.readme = self.root / "README.md"
        self.readme.write_text(
            "# Skills\n\n[Example](skills/example-site/SKILL.md)\n",
            encoding="utf-8",
        )

    def assert_problem(self, fragment):
        problems = VALIDATOR.check_repo(self.root)
        self.assertTrue(
            any(fragment in problem for problem in problems),
            f"Expected {fragment!r}; received {problems!r}",
        )

    def test_complete_fixture_passes(self):
        self.assertEqual(VALIDATOR.check_repo(self.root), [])

    def test_missing_skill_is_reported(self):
        self.main.unlink()
        self.assert_problem("No skills/*/SKILL.md")

    def test_frontmatter_is_required(self):
        self.main.write_text(self.body, encoding="utf-8")
        self.assert_problem("missing frontmatter")

    def test_malformed_or_duplicate_fields_are_reported(self):
        for metadata in (
            "name: example-site\ndescription:",
            "name: example-site\ndescription: First\ndescription: Second",
            "name: example-site\ndescription: Good\nunknown: value",
        ):
            with self.subTest(metadata=metadata):
                self.main.write_text(
                    f"---\n{metadata}\n---\n{self.body}", encoding="utf-8"
                )
                self.assert_problem("expected unique single-line")

    def test_invalid_name_is_reported(self):
        self.main.write_text(
            self.frontmatter.replace("example-site", "Example_Site") + self.body,
            encoding="utf-8",
        )
        self.assert_problem("invalid name")

    def test_directory_must_match_name(self):
        self.main.write_text(
            self.frontmatter.replace("example-site", "different-site") + self.body,
            encoding="utf-8",
        )
        self.assert_problem("name must match directory")

    def test_missing_readme_and_reference_are_reported(self):
        self.readme.unlink()
        (self.skill / "references" / "guide.md").unlink()
        self.assert_problem("Missing README.md")
        self.assert_problem("broken bundled link")

    def test_bundled_links_cannot_escape_repository(self):
        for target in ("../../../outside.md", "..%2F..%2F..%2Foutside.md"):
            with self.subTest(target=target):
                self.main.write_text(
                    self.frontmatter + f"\n[Outside]({target})\n", encoding="utf-8"
                )
                self.assert_problem("bundled link escapes repository")

    def test_external_urls_and_fragment_links_are_not_files(self):
        self.main.write_text(
            self.frontmatter
            + self.body
            + "\n[Web](https://example.com/path) [Section](#example)\n",
            encoding="utf-8",
        )
        self.assertEqual(VALIDATOR.check_repo(self.root), [])

    def test_unfinished_markers_in_references_are_reported(self):
        reference = self.skill / "references" / "guide.md"
        for marker in ("TODO", "TBD", "FIXME"):
            with self.subTest(marker=marker):
                reference.write_text(f"# Guidance\n\n{marker}: finish.\n", encoding="utf-8")
                self.assert_problem("unfinished template marker")

    def test_description_length_boundary(self):
        for length, valid in ((1, True), (1024, True), (1025, False)):
            with self.subTest(length=length):
                self.main.write_text(
                    "---\nname: example-site\ndescription: "
                    + "x" * length
                    + "\n---\n"
                    + self.body,
                    encoding="utf-8",
                )
                if valid:
                    self.assertEqual(VALIDATOR.check_repo(self.root), [])
                else:
                    self.assert_problem("description must contain 1–1024")

    def test_agent_metadata_requires_named_prompt(self):
        self.agent_metadata.unlink()
        self.assert_problem("agent metadata must include the named default prompt")
        self.agent_metadata.write_text(
            'interface:\n  default_prompt: "Build something."\n', encoding="utf-8"
        )
        self.assert_problem("agent metadata must include the named default prompt")


if __name__ == "__main__":
    unittest.main()
