import importlib.util
import os
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), "update-readme.py")
spec = importlib.util.spec_from_file_location("update_readme", SCRIPT)
update_readme = importlib.util.module_from_spec(spec)
spec.loader.exec_module(update_readme)


class UpdateReadmeTests(unittest.TestCase):
    def test_build_lines_uses_real_repo_names(self):
        repos = [
            {"name": "gesture-control", "description": "Hand tracking"},
            {"name": "unrelated", "description": "Ignored"},
        ]
        lines = update_readme.build_lines(repos)
        self.assertEqual(len(lines), 1)
        self.assertIn("[gesture-control](https://github.com/Eli-Mira/gesture-control)", lines[0])
        self.assertIn("Hand tracking", lines[0])

    def test_replace_section_keeps_the_rest_and_is_idempotent(self):
        content = "# Eli\n\n<!-- projects:start -->\nold line\n<!-- projects:end -->\n\n## Elsewhere\nlink\n"
        once = update_readme.replace_section(content, ["- new line"])
        self.assertIn("- new line", once)
        self.assertIn("## Elsewhere", once)
        self.assertNotIn("old line", once)
        self.assertEqual(update_readme.replace_section(once, ["- new line"]), once)

    def test_curated_project_descriptions_survive_sync(self):
        content = (
            "<!-- projects:start -->\n"
            "- [erp-medical-dms](https://github.com/Eli-Mira/erp-medical-dms): hand written line\n"
            "- [HarnessXGate](https://github.com/Eli-Mira/HarnessXGate): hand written line\n"
            "- [gesture-control](https://github.com/Eli-Mira/gesture-control): hand written line\n"
            "- [hearth-pos](https://github.com/Eli-Mira/hearth-pos): hand written line\n"
            "<!-- projects:end -->\n"
        )
        self.assertEqual(update_readme.replace_section(content, ["- api line"]), content)

    def test_missing_markers_leave_content_alone(self):
        content = "# Eli\n\nno markers here\n"
        self.assertEqual(update_readme.replace_section(content, ["- x"]), content)


if __name__ == "__main__":
    unittest.main()
