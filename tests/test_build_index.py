import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_index.py"
spec = importlib.util.spec_from_file_location("indexer", SCRIPT)
indexer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(indexer)


def user(mid, text):
    return {"id": mid, "type": "userMessage", "content": [{"type": "text", "text": text}]}


def final(mid, text):
    return {"id": mid, "type": "agentMessage", "phase": "final_answer", "text": text}


def snapshot(items=None):
    return {"thread": {"id": "synthetic-thread", "title": "Synthetic"}, "captured_at": "2026-01-03T00:00:00Z",
            "page": {"hasMore": False}, "export_scope": "Synthetic fixture",
            "turns": [{"id": "t1", "startedAt": "2026-01-01T12:00:00Z", "completedAt": "2026-01-02T12:00:00Z",
                       "items": items or [user("u1", "Build"), final("a1", "Built")]}]}


class IndexTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.inputs = self.root / "inputs"
        self.inputs.mkdir()

    def save(self, data, name="a.json"):
        (self.inputs / name).write_text(json.dumps(data), encoding="utf-8")

    def test_no_feedback_stays_unknown(self):
        self.save(snapshot())
        _, cards, _ = indexer.collect(self.inputs)
        self.assertIsNone(cards[0]["score"])
        self.assertIsNone(cards[0]["next_feedback_candidate"])

    def test_stage_approval_is_only_candidate(self):
        self.save(snapshot([user("u1", "Plan"), final("a1", "Proposal"), user("u2", "Start implementing")]))
        _, cards, _ = indexer.collect(self.inputs)
        self.assertIsNone(cards[0]["score"])
        self.assertEqual(cards[0]["next_feedback_candidate"]["ref"]["message_id"], "u2")

    def test_same_text_different_ids_survive(self):
        self.save(snapshot([user("u1", "Continue"), user("u2", "Continue"), final("a1", "Done")]))
        _, cards, _ = indexer.collect(self.inputs)
        self.assertEqual(len(cards[0]["requests"]), 2)

    def test_identical_turns_deduplicate(self):
        self.save(snapshot())
        self.save(snapshot(), "b.json")
        _, cards, quality = indexer.collect(self.inputs)
        self.assertEqual(len(cards), 1)
        self.assertEqual(quality["duplicate_turns"], 1)

    def test_conflicting_turn_stops_before_output(self):
        self.save(snapshot())
        self.save(snapshot([user("u1", "Different")]), "b.json")
        result = subprocess.run([sys.executable, str(SCRIPT), "--input", str(self.inputs), "--out", str(self.root / "out")], capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertFalse((self.root / "out").exists())

    def test_message_conflict_detected(self):
        self.save(snapshot([user("u1", "A"), user("u1", "B")]))
        with self.assertRaisesRegex(ValueError, "Conflicting message"):
            indexer.collect(self.inputs)

    def test_overlap_and_exclusion(self):
        self.save(snapshot())
        _, cards, quality = indexer.collect(self.inputs, indexer.instant("2026-01-02T00:00:00Z"), indexer.instant("2026-01-03T00:00:00Z"))
        self.assertEqual(len(cards), 1)
        self.assertEqual(quality["boundary_overlap_turns"], 1)
        _, cards, _ = indexer.collect(self.inputs, indexer.instant("2026-01-04T00:00:00Z"))
        self.assertEqual(cards, [])

    def test_half_open_window_boundaries(self):
        self.save(snapshot())
        _, cards, _ = indexer.collect(self.inputs, indexer.instant("2026-01-02T12:00:00Z"), indexer.instant("2026-01-03T00:00:00Z"))
        self.assertEqual(cards, [])
        _, cards, _ = indexer.collect(self.inputs, indexer.instant("2026-01-01T00:00:00Z"), indexer.instant("2026-01-01T12:00:00Z"))
        self.assertEqual(cards, [])

    def test_unzoned_timestamp_rejected(self):
        with self.assertRaisesRegex(ValueError, "timezone"):
            indexer.instant("2026-01-02T00:00:00")

    def test_truncation_keeps_source_reference(self):
        self.save(snapshot([user("u1", "x" * 500), final("a1", "Built")]))
        _, cards, _ = indexer.collect(self.inputs, excerpt_chars=80)
        request = cards[0]["requests"][0]
        self.assertTrue(request["excerpt"]["truncated"])
        self.assertEqual(request["excerpt"]["original_chars"], 500)
        self.assertEqual(len(request["ref"]["source_sha256"]), 64)

    def test_open_turn_preserved(self):
        data = snapshot([user("u1", "Work in progress")])
        data["turns"][0]["completedAt"] = None
        self.save(data)
        _, cards, _ = indexer.collect(self.inputs)
        self.assertTrue(cards[0]["open_turn"])
        self.assertIsNone(cards[0]["delivery"])

    def test_clarification_reply_is_user_feedback(self):
        self.save(snapshot([final("a1", "Proposal"), user("u2", "<send_user_message_question_reply>Yes</send_user_message_question_reply>")]))
        _, cards, _ = indexer.collect(self.inputs)
        self.assertIsNotNone(cards[0]["next_feedback_candidate"])

    def test_injected_context_is_not_a_user_request(self):
        self.save(snapshot([user("u0", "# AGENTS.md instructions\nUse Chinese."), user("u1", "Real request"), final("a1", "Done")]))
        _, cards, _ = indexer.collect(self.inputs)
        self.assertEqual([m["ref"]["message_id"] for m in cards[0]["requests"]], ["u1"])
        self.assertEqual([m["ref"]["message_id"] for m in cards[0]["context_messages"]], ["u0"])

    def test_invalid_nested_shape_fails_cleanly(self):
        self.save(snapshot(["not-an-item"]))
        args = [sys.executable, str(SCRIPT), "--input", str(self.inputs), "--out", str(self.root / "out")]
        result = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 2)
        self.assertIn("Index failed", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertFalse((self.root / "out").exists())

    def test_source_paths_are_relative_by_default(self):
        self.save(snapshot())
        sources, cards, quality = indexer.collect(self.inputs)
        self.assertEqual(sources[0]["path"], "a.json")
        self.assertNotIn(str(self.root), sources[0]["path"])
        self.assertEqual(quality["path_mode"], "relative")

    def test_question_shaped_delivery_is_flagged(self):
        self.save(snapshot([user("u1", "Review"), final("a1", "Which platform?")]))
        _, cards, quality = indexer.collect(self.inputs)
        self.assertTrue(cards[0]["delivery_looks_like_question"])
        self.assertEqual(quality["question_like_deliveries"], 1)

    def test_question_flag_uses_full_text_not_excerpt(self):
        self.save(snapshot([user("u1", "Review"), final("a1", "x" * 200 + "?")]))
        _, cards, _ = indexer.collect(self.inputs, excerpt_chars=80)
        self.assertTrue(cards[0]["delivery_looks_like_question"])

    def test_last_user_message_uses_full_available_excerpt(self):
        self.save(snapshot([user("u1", "First instruction"), user("u2", "Latest instruction"), final("a1", "Done")]))
        _, cards, _ = indexer.collect(self.inputs)
        self.assertEqual(cards[0]["last_user_message"], "Latest instruction")

    def test_cli_manifest_and_no_overwrite(self):
        self.save(snapshot())
        args = [sys.executable, str(SCRIPT), "--input", str(self.inputs), "--out", str(self.root / "out")]
        self.assertEqual(subprocess.run(args, capture_output=True).returncode, 0)
        manifest = json.loads((self.root / "out" / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["status"], "complete")
        self.assertEqual(len(manifest["artifacts_sha256"]), 3)
        before = (self.root / "out" / "task-candidates.jsonl").read_bytes()
        self.assertEqual(subprocess.run(args, capture_output=True).returncode, 2)
        self.assertEqual(before, (self.root / "out" / "task-candidates.jsonl").read_bytes())

    def assert_cli_invalid_without_output(self, data):
        self.save(data)
        out = self.root / "invalid-out"
        result = subprocess.run([sys.executable, "-X", "utf8", "-B", str(SCRIPT), "--input", str(self.inputs), "--out", str(out)], capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("Index failed", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertFalse(out.exists())

    def test_invalid_titles_fail_before_writing(self):
        for title in (None, 123, [], {}):
            with self.subTest(title=title):
                data = snapshot()
                data["thread"]["title"] = title
                self.assert_cli_invalid_without_output(data)

    def test_malformed_text_blocks_fail_before_writing(self):
        for content in (["lost request"], [None], [{"type": "text"}], [{"type": "text", "text": None}], [{"text": "missing type"}], {"type": "text", "text": "not a list"}):
            with self.subTest(content=content):
                data = snapshot()
                data["turns"][0]["items"][0]["content"] = content
                self.assert_cli_invalid_without_output(data)
        for text in (None, [], 123):
            with self.subTest(text=text):
                self.assert_cli_invalid_without_output(snapshot([{"id": "u1", "type": "userMessage", "text": text}]))

    def test_nontext_blocks_are_counted_without_losing_text(self):
        data = snapshot()
        data["turns"][0]["items"][0]["content"].append({"type": "image", "url": "synthetic.png"})
        self.save(data)
        _, cards, quality = indexer.collect(self.inputs)
        self.assertEqual(cards[0]["last_user_message"], "Build")
        self.assertEqual(quality["ignored_nontext_content_blocks"], 1)

    def test_open_capture_conflict_is_independent_of_filename_order(self):
        import copy
        early = snapshot([user("u1", "Build")])
        early["turns"][0]["completedAt"] = None
        early["captured_at"] = "2026-01-02T00:00:00Z"
        late = copy.deepcopy(early)
        late["captured_at"] = "2026-01-04T00:00:00Z"
        for first, second in ((early, late), (late, early)):
            self.save(first, "a.json")
            self.save(second, "b.json")
            with self.assertRaisesRegex(ValueError, "Conflicting turn"):
                indexer.collect(self.inputs, indexer.instant("2026-01-03T00:00:00Z"))
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), "--input", str(self.inputs), "--out", str(self.root / "out")], capture_output=True)
        self.assertEqual(result.returncode, 2)
        self.assertFalse((self.root / "out").exists())

    def test_completed_turn_dedup_ignores_capture_time(self):
        import copy
        data = snapshot()
        later = copy.deepcopy(data)
        later["captured_at"] = "2026-01-04T00:00:00Z"
        self.save(data)
        self.save(later, "b.json")
        _, cards, quality = indexer.collect(self.inputs)
        self.assertEqual(len(cards), 1)
        self.assertEqual(quality["duplicate_turns"], 1)

    def test_missing_or_tied_starts_do_not_invent_cross_turn_feedback(self):
        import copy
        for start in (None, "2026-01-01T12:00:00Z"):
            with self.subTest(start=start):
                data = snapshot()
                later = copy.deepcopy(data["turns"][0])
                later.update(id="later", startedAt=start, items=[user("u2", "Accept"), final("a2", "OK")])
                data["turns"].append(later)
                self.save(data)
                _, cards, quality = indexer.collect(self.inputs)
                self.assertEqual(quality["ambiguous_order_threads"], ["synthetic-thread"])
                for card in cards:
                    self.assertIsNone(card["next_feedback_candidate"])
                    self.assertEqual(card["feedback_order_basis"], "unknown_turn_order")

    def test_same_turn_feedback_survives_missing_start(self):
        data = snapshot([user("u1", "Plan"), final("a1", "Proposal"), user("u2", "Proceed")])
        data["turns"][0]["startedAt"] = None
        self.save(data)
        _, cards, _ = indexer.collect(self.inputs)
        self.assertEqual(cards[0]["next_feedback_candidate"]["ref"]["message_id"], "u2")
        self.assertEqual(cards[0]["feedback_order_basis"], "same_turn_item_order")

    def test_known_turn_order_keeps_cross_turn_feedback(self):
        import copy
        data = snapshot()
        later = copy.deepcopy(data["turns"][0])
        later.update(id="later", startedAt="2026-01-02T13:00:00Z", completedAt="2026-01-02T14:00:00Z", items=[user("u2", "Accepted")])
        data["turns"].insert(0, later)
        self.save(data)
        _, cards, quality = indexer.collect(self.inputs)
        first = next(c for c in cards if c["turn_id"] == "t1")
        self.assertEqual(first["next_feedback_candidate"]["ref"]["message_id"], "u2")
        self.assertEqual(first["feedback_order_basis"], "turn_start_order")
        self.assertEqual(quality["ambiguous_order_threads"], [])


if __name__ == "__main__":
    unittest.main()
