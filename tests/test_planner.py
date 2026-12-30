import copy
import json
from pathlib import Path
import unittest
from melani_studio.planner import build_plan, PlanError

class PlannerTests(unittest.TestCase):
    def source(self):
        return json.loads(Path("examples/demo_project.json").read_text(encoding="utf-8"))

    def test_deterministic_timeline(self):
        plan = build_plan(self.source())
        self.assertEqual(plan, build_plan(self.source()))
        self.assertEqual(plan["output_profile"]["duration_seconds"], 7)
        self.assertEqual(plan["timeline"][1]["start_seconds"], 3)
        self.assertEqual(plan["status"], "planned")

    def test_no_external_operations(self):
        plan = build_plan(self.source())
        self.assertFalse(plan["render"]["enabled"])
        self.assertFalse(plan["publication"]["enabled"])
        self.assertIsNone(plan["publication"]["remote_id"])
        self.assertFalse(plan["analytics"]["enabled"])

    def test_reject_unknown_character(self):
        source = self.source()
        source["scenes"][0]["character_ids"] = ["unknown"]
        with self.assertRaises(PlanError):
            build_plan(source)

    def test_require_rights(self):
        source = self.source()
        source["assets"][0]["rights"] = "unknown"
        with self.assertRaises(PlanError):
            build_plan(source)

    def test_reject_invalid_duration(self):
        source = self.source()
        source["scenes"][0]["seconds"] = -1
        with self.assertRaises(PlanError):
            build_plan(source)

    def test_reject_duplicate_scene(self):
        source = self.source()
        source["scenes"].append(copy.deepcopy(source["scenes"][1]))
        with self.assertRaises(PlanError):
            build_plan(source)
