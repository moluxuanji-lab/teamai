"""Exercise each Qt Skill as a standalone package, with synthetic report inputs."""

import ast
from copy import deepcopy
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

SKILLS = Path(__file__).resolve().parents[1] / "skills"
PACKAGES = {"qml": "Q", "widgets": "W"}
REQUIRED_FILES = {
    "assets/report-template.json",
    "references/design-baseline.md",
    "references/sources.md",
    "references/stack-review.md",
    "scripts/validate_report.py",
}


def skill_path(stack):
    return SKILLS / f"qt-{stack}-fluent-review"


def documented_ids(path):
    return re.findall(r"^\| ([DQW][0-9]{2}) \|", path.read_text(encoding="utf-8"), re.MULTILINE)


class PackageTests(unittest.TestCase):
    def test_local_links_are_present_and_stay_inside_each_skill(self):
        for stack in PACKAGES:
            root = skill_path(stack)
            entry_links = set()
            for document in root.rglob("*.md"):
                links = re.findall(r"\]\(([^)]+)\)", document.read_text(encoding="utf-8"))
                for link in links:
                    if "://" in link:
                        continue
                    with self.subTest(stack=stack, document=document.name, link=link):
                        relative_path = link.partition("#")[0]
                        target = (document.parent / relative_path).resolve() if relative_path else document
                        self.assertTrue(target.is_relative_to(root))
                        self.assertTrue(target.is_file())
                        if document.name == "SKILL.md":
                            entry_links.add(target.relative_to(root).as_posix())
            self.assertEqual(REQUIRED_FILES, entry_links)

    def test_documented_rules_template_and_version_match(self):
        for stack, prefix in PACKAGES.items():
            with self.subTest(stack=stack):
                root = skill_path(stack)
                docs = documented_ids(root / "references/design-baseline.md")
                docs += documented_ids(root / "references/stack-review.md")
                template = json.loads((root / "assets/report-template.json").read_text(encoding="utf-8"))
                expected = [f"D{index:02}" for index in range(1, 22)]
                expected += [f"{prefix}{index:02}" for index in range(1, 11)]
                self.assertEqual(expected, docs)
                self.assertEqual(docs, [item["id"] for item in template["checks"]])
                self.assertIn(template["skill_version"], (root / "SKILL.md").read_text(encoding="utf-8"))

    def test_portable_copies_stay_in_sync(self):
        qml = skill_path("qml")
        widgets = skill_path("widgets")
        relative = "references/design-baseline.md"
        self.assertEqual((qml / relative).read_bytes(), (widgets / relative).read_bytes())
        relative = "scripts/validate_report.py"
        qml_script = (qml / relative).read_text(encoding="utf-8")
        widget_script = (widgets / relative).read_text(encoding="utf-8")
        self.assertEqual(qml_script.replace('STACK_PREFIX = "Q"', 'STACK_PREFIX = "W"'), widget_script)
        ast.parse(qml_script, feature_version=(3, 9))
        ast.parse(widget_script, feature_version=(3, 9))


class ReportCases:
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        area = Path(temp.name)
        package = area / "standalone-skill"
        shutil.copytree(skill_path(self.stack), package)
        self.script = package / "scripts/validate_report.py"
        self.template = json.loads((package / "assets/report-template.json").read_text(encoding="utf-8"))
        self.root = area / "project-evidence"
        self.root.mkdir()
        self.report_path = self.root / "report.json"

        logs = self.root / "evidence dir"
        logs.mkdir()
        for name in ("build.txt", "matrix.txt", "observation.txt"):
            (logs / name).write_text("Synthetic CLI test fixture.\n", encoding="utf-8")
        self.artifact = "evidence dir/observation.txt"
        self.report = deepcopy(self.template)
        self.report.update(
            project="fixture",
            build_id="fixture-build",
            qt_version="6.x fixture",
            environment="synthetic",
            scope="validator test",
            matrix_summary="fixture matrix",
            reviewer="fixture reviewer",
            build_exit_code=0,
            build_log="evidence dir/build.txt",
            matrix_results="evidence dir/matrix.txt",
            evidence_reviewed=True,
        )
        for check in self.report["checks"]:
            check.update(status="PASS", evidence=[self.artifact])
        self.check("D19")["touch_evidence"] = {
            "input": "physical_touch",
            "device_model": "fixture device",
            "windows_build": "fixture Windows",
            "display_setup": "fixture resolution and scaling",
        }

    def check(self, check_id):
        return next(item for item in self.report["checks"] if item["id"] == check_id)

    def invocation(self, *flags):
        return subprocess.run(
            [sys.executable, str(self.script), str(self.report_path), *flags],
            cwd=self.root.parent,
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=10,
        )

    def validate_report(self, expected_code, expected_text, *flags, data=None):
        self.report_path.write_text(json.dumps(self.report if data is None else data), encoding="utf-8")
        self.assert_outcome(self.invocation(*flags), expected_code, expected_text)

    def assert_outcome(self, result, expected_code, expected_text):
        self.assertEqual(result.returncode, expected_code, result.stdout + result.stderr)
        self.assertIn(expected_text, result.stdout)
        self.assertEqual(result.stderr, "")
        if expected_code:
            self.assertTrue(result.stdout.startswith("BLOCKED\n"), result.stdout)

    def additional(self):
        return {
            "id": "EXT-WINDOW-01",
            "title": "Official guideline fixture",
            "source": "https://learn.microsoft.com/en-us/windows/apps/design/",
            "status": "PASS",
            "reason": "",
            "evidence": [self.artifact],
        }

    def test_accepts_reviewed_report_with_physical_touch(self):
        self.validate_report(0, "REPORT STRUCTURE PASS")

    def test_accepts_justified_scope_exclusion_and_extra_official_rule(self):
        self.check("D19").update(status="NOT_APPLICABLE", reason="Acceptance scope excludes touch.")
        self.report["additional_checks"].append(self.additional())
        self.validate_report(0, "REPORT STRUCTURE PASS")

    def test_blank_template_is_not_a_pass(self):
        self.validate_report(1, "D21: gate blocked (NOT_RUN)", data=self.template)

    def test_incomplete_and_unknown_statuses(self):
        for status in ("FAIL", "BLOCKED", "NOT_RUN", "passed", []):
            with self.subTest(status=status):
                self.check("D08")["status"] = status
                self.validate_report(1, "D08:")

    def test_na_requires_reason_and_core_checks_require_pass(self):
        self.check("D19")["status"] = "NOT_APPLICABLE"
        self.validate_report(1, "D19: missing N/A reason")
        self.check("D19")["reason"] = "Touch excluded by the fixture scope."
        for check_id in ("D20", "D21", f"{PACKAGES[self.stack]}01"):
            with self.subTest(check_id=check_id):
                row = self.check(check_id)
                row.update(status="NOT_APPLICABLE", reason="Scope")
                self.validate_report(1, f"{check_id}: required check must pass")
                row["status"] = "PASS"

    def test_missing_duplicate_and_other_stack_ids(self):
        original = self.report["checks"]
        cases = (
            (original[1:], "missing check D01"),
            (original + [original[0]], "unexpected/duplicate ID: D01"),
            (original + [{"id": "W01" if self.stack == "qml" else "Q01"}], "unexpected/duplicate ID"),
        )
        for checks, message in cases:
            with self.subTest(message=message):
                self.report["checks"] = checks
                self.validate_report(1, message)

    def test_other_stack_report_is_rejected(self):
        other = "widgets" if self.stack == "qml" else "qml"
        template = skill_path(other) / "assets/report-template.json"
        self.report["checks"] = json.loads(template.read_text(encoding="utf-8"))["checks"]
        self.validate_report(1, f"missing check {PACKAGES[self.stack]}01")

    def test_touch_requires_real_input_and_device_metadata(self):
        touch = self.check("D19")["touch_evidence"]
        touch["input"] = "synthesized_touch"
        self.validate_report(1, "physical or Windows system-level touch evidence required")
        touch["input"] = "physical_touch"
        for field in ("device_model", "windows_build", "display_setup"):
            with self.subTest(field=field):
                value = touch.pop(field)
                self.validate_report(1, "missing touch device or display metadata")
                touch[field] = value

    def test_accepts_windows_system_simulation_with_keyboard_evidence(self):
        touch = self.check("D19")["touch_evidence"]
        touch.update(input="windows_system_simulation",
                     simulation_method="Windows platform injection fixture",
                     keyboard_evidence=self.artifact)
        self.validate_report(0, "REPORT STRUCTURE PASS")

    def test_windows_simulation_cannot_skip_method_or_system_keyboard(self):
        touch = self.check("D19")["touch_evidence"]
        touch["input"] = "windows_system_simulation"
        self.validate_report(1, "missing Windows simulation method")
        touch["simulation_method"] = "Windows platform injection fixture"
        for evidence in ("", "../outside.log", "missing.log", "C:/keyboard.log"):
            with self.subTest(evidence=evidence):
                touch["keyboard_evidence"] = evidence
                self.validate_report(1, "Windows touch keyboard evidence")

    def test_evidence_requires_nonempty_contained_relative_file(self):
        outside = self.root.parent / "outside.log"
        outside.write_text("outside", encoding="utf-8")
        (self.root / "empty.log").touch()
        target = self.check("D01")
        invalid = (
            [],
            "evidence dir",
            [str(self.root / self.artifact)],
            ["C:/reports/evidence.log"],
            ["C:evidence.log"],
            ["../outside.log"],
            ["missing.log"],
            ["empty.log"],
            ["evidence dir"],
            [None],
        )
        for evidence in invalid:
            with self.subTest(evidence=evidence):
                target["evidence"] = evidence
                self.validate_report(1, "D01:")

    def test_symlink_cannot_escape_report_directory(self):
        outside = self.root.parent / "outside.log"
        outside.write_text("outside", encoding="utf-8")
        link = self.root / "escape.log"
        try:
            link.symlink_to(outside)
        except OSError as error:
            self.skipTest(f"symlinks unavailable: {error}")
        self.check("D01")["evidence"] = [link.name]
        self.validate_report(1, "outside report: escape.log")

    def test_current_report_metadata_and_artifacts_are_required(self):
        cases = (
            ("schema_version", 2.0, "schema_version must be 2"),
            ("skill_version", "0.1.1", "skill_version must be 0.2.1"),
            ("reviewer", "", "missing reviewer"),
            ("build_exit_code", 1, "build_exit_code must be 0"),
            ("build_exit_code", False, "build_exit_code must be 0"),
            ("evidence_reviewed", "true", "evidence_reviewed must be true"),
            ("build_log", "missing.txt", "build_log:"),
            ("matrix_results", "", "matrix_results:"),
            ("open_issues", ["unresolved issue"], "open_issues must be an empty list"),
        )
        for field, value, message in cases:
            with self.subTest(field=field, value=value):
                data = {**self.report, field: value}
                self.validate_report(1, message, data=data)

    def test_additional_checks_use_same_gate(self):
        item = self.additional()
        for override, message in (
            ({"status": "FAIL"}, "gate blocked (FAIL)"),
            ({"status": "NOT_APPLICABLE"}, "missing N/A reason"),
            ({"evidence": []}, "no evidence"),
            ({"source": "local-path"}, "source must be an HTTPS URL"),
            ({"title": ""}, "missing title"),
            ({"id": "D01"}, "unexpected/duplicate ID: D01"),
        ):
            with self.subTest(override=override):
                self.report["additional_checks"] = [{**item, **override}]
                self.validate_report(1, message)
        self.report["additional_checks"] = [item, item]
        self.validate_report(1, "unexpected/duplicate ID: EXT-WINDOW-01")
        self.report["additional_checks"] = {}
        self.validate_report(1, "additional_checks must be a list")

    def test_rejects_malformed_or_ambiguous_json(self):
        for value, message in (
            ("{not-json", "Expecting property name"),
            ("[]", "report must be an object"),
            ('{"schema_version": 2, "schema_version": 2}', "duplicate JSON key"),
        ):
            with self.subTest(value=value):
                self.report_path.write_text(value, encoding="utf-8")
                self.assert_outcome(self.invocation(), 1, message)

    def test_legacy_compatibility_is_explicit_and_keeps_old_touch_gate(self):
        self.validate_report(1, "--legacy requires an unversioned report", "--legacy")
        old_fields = {
            "project", "build_id", "qt_version", "environment", "scope", "matrix_summary", "checks", "open_issues",
        }
        self.report = {key: self.report[key] for key in old_fields}
        self.report["checks"] = [item for item in self.report["checks"] if item["id"] not in ("D20", "D21")]
        self.validate_report(1, "schema_version must be 2")
        self.validate_report(0, "LEGACY FORMAT VALID", "--legacy")
        self.check("D19")["touch_evidence"]["input"] = "mouse"
        self.validate_report(1, "physical or Windows system-level touch evidence required", "--legacy")


class QmlReportTests(ReportCases, unittest.TestCase):
    stack = "qml"


class WidgetsReportTests(ReportCases, unittest.TestCase):
    stack = "widgets"


if __name__ == "__main__":
    unittest.main()
