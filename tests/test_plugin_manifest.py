"""plugin.json at the repository root is the Agent Plugins manifest Hermes Agent reads. It repeats the
Claude plugin manifest, so the two must agree. Run: python -m unittest discover tests"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
SHARED = ["name", "version", "description", "author", "homepage", "repository", "license", "keywords"]


def load(*parts):
    return json.loads(ROOT.joinpath(*parts).read_text(encoding="utf-8"))


class PluginManifestTest(unittest.TestCase):
    def test_agent_plugin_manifest_matches_claude_manifest(self):
        agent = load("plugin.json")
        claude = load("skills", "work-humanizer", ".claude-plugin", "plugin.json")
        self.assertEqual(agent.get("$schema"), SCHEMA)
        self.assertEqual(set(agent) - {"$schema", *SHARED}, set())
        for field in SHARED:
            self.assertEqual(agent.get(field), claude.get(field), f"plugin.json {field} differs")

    def test_hermes_finds_the_skill_where_the_manifest_sits(self):
        # Agent Plugins loads skills/<name>/SKILL.md beside plugin.json, which is why the
        # manifest sits at the repository root and not inside skills/work-humanizer/.
        self.assertTrue((ROOT / "skills" / "work-humanizer" / "SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
