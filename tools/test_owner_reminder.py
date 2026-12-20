#!/usr/bin/env python3
"""Hermetic tests for tools/owner_reminder.py (no network, no live CSVs, no state writes).

Run from tools/:  python3 -m unittest test_owner_reminder -v
Run from root:    python3 -m unittest tools.test_owner_reminder -v
"""
import os
import sys
import tempfile
import unittest
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import owner_reminder as OR  # noqa: E402

NOW = datetime(2026, 12, 10, 3, 15, 0)
LIVE_OK = ({"PASS": 17, "TODO": 0, "MANUAL": 3},
           ["cost_model", "demo_evidence", "edge_evidence"])
FEED_CLEAN = {"holes": [], "summary": {"total": 0, "both": [], "exposed": [],
                                       "lost_open_minutes": 0}}
FEED_HOLES = {"holes": [
    {"kind": "BOTH FEEDS DOWN", "start": "2026-12-07 16:57", "end": "2026-12-07 20:55",
     "open_min": 238, "trades": [{"num": 1198, "side": "SELL"}]},
    {"kind": "BOTH FEEDS DOWN", "start": "2026-12-07 23:10", "end": "2026-12-08 10:18",
     "open_min": 668, "trades": [{"num": 1198, "side": "SELL"}]},
], "summary": {"total": 2, "both": [
    {"kind": "BOTH FEEDS DOWN", "start": "2026-12-07 16:57", "end": "2026-12-07 20:55",
     "open_min": 238, "trades": [{"num": 1198, "side": "SELL"}]},
    {"kind": "BOTH FEEDS DOWN", "start": "2026-12-07 23:10", "end": "2026-12-08 10:18",
     "open_min": 668, "trades": [{"num": 1198, "side": "SELL"}]},
], "exposed": [
    {"kind": "BOTH FEEDS DOWN", "start": "2026-12-07 16:57", "end": "2026-12-07 20:55",
     "open_min": 238, "trades": [{"num": 1198, "side": "SELL"}]},
    {"kind": "BOTH FEEDS DOWN", "start": "2026-12-07 23:10", "end": "2026-12-08 10:18",
     "open_min": 668, "trades": [{"num": 1198, "side": "SELL"}]},
], "lost_open_minutes": 906}}


def fresh_state():
    return {"last_hash": None, "last_sent": None,
            "last_standing_sent": None, "history": []}


class TestEnvFile(unittest.TestCase):
    def test_read_env_file_parses_and_strips_quotes(self):
        with tempfile.NamedTemporaryFile("w", suffix=".env", delete=False) as f:
            f.write("# comment\nGOLD_OWNER_REMINDER=0\n"
                    "export GOLD_OWNER_REMINDER_COOLDOWN_H=\"12\"\n"
                    "BADLINE\n\nGOLD_OWNER_REMINDER_STANDING_DAYS=3\n")
            path = f.name
        try:
            vals = OR.read_env_file(path)
            self.assertEqual(vals["GOLD_OWNER_REMINDER"], "0")
            self.assertEqual(vals["GOLD_OWNER_REMINDER_COOLDOWN_H"], "12")
            self.assertEqual(vals["GOLD_OWNER_REMINDER_STANDING_DAYS"], "3")
            self.assertNotIn("BADLINE", vals)
        finally:
            os.unlink(path)

    def test_read_env_file_missing_is_empty(self):
        self.assertEqual(OR.read_env_file("/nonexistent/.env"), {})

    def test_apply_env_file_env_wins_and_only_copies_keys(self):
        with tempfile.NamedTemporaryFile("w", suffix=".env", delete=False) as f:
            f.write("GOLD_OWNER_REMINDER=0\nTELEGRAM_BOT_TOKEN=secret\n")
            path = f.name
        try:
            env = {"GOLD_OWNER_REMINDER": "1"}
            filled = OR.apply_env_file(path, environ=env)
            self.assertEqual(env["GOLD_OWNER_REMINDER"], "1")  # env wins
            self.assertNotIn("TELEGRAM_BOT_TOKEN", env)  # never copied
            self.assertEqual(filled, [])
        finally:
            os.unlink(path)

    def test_limits_malformed_falls_back(self):
        lim = OR.reminder_limits({"GOLD_OWNER_REMINDER_COOLDOWN_H": "abc",
                                  "GOLD_OWNER_REMINDER_STANDING_DAYS": "-5"})
        self.assertEqual(lim["cooldown_hours"], OR.DEFAULT_COOLDOWN_H)
        self.assertEqual(lim["standing_days"], OR.DEFAULT_STANDING_DAYS)


class TestDecide(unittest.TestCase):
    def test_clean_feed_fresh_handoff_is_standing_only_due_first_time(self):
        d = OR.decide(feed=FEED_CLEAN, handoff=("FRESH", "ok"), live=LIVE_OK,
                      now=NOW, state=fresh_state())
        self.assertTrue(d["needs_owner"])  # standing blockers always true
        self.assertFalse(d["urgent"])
        self.assertTrue(d["due"])  # first standing reminder is due
        self.assertIn("NEEDS YOU", d["line"])
        self.assertIn("standing", d["line"])

    def test_resolved_a8_is_not_a_standing_reminder(self):
        self.assertEqual([item[0] for item in OR.STANDING], ["A2", "B5"])

    def test_feed_holes_are_urgent_and_name_exposed_trade(self):
        d = OR.decide(feed=FEED_HOLES, handoff=("FRESH", "ok"), live=LIVE_OK,
                      now=NOW, state=fresh_state())
        self.assertTrue(d["due"])
        self.assertEqual([r["key"] for r in d["urgent"]], ["feed"])
        self.assertIn("#1198", d["message"])
        self.assertIn("BOTH FEEDS DOWN", d["message"])
        self.assertIn("paper only", d["message"].lower())

    def test_same_urgent_within_cooldown_is_suppressed(self):
        first = OR.decide(feed=FEED_HOLES, handoff=("FRESH", "ok"), live=LIVE_OK,
                          now=NOW, state=fresh_state())
        state = fresh_state()
        OR.record_report(state, first, path="/nonexistent/state.json")
        # record_report tries to write; force the in-memory state instead.
        state = {"last_hash": first["hash"],
                 "last_sent": NOW.strftime("%Y-%m-%d %H:%M:%S"),
                 "last_standing_sent": None, "history": []}
        second = OR.decide(feed=FEED_HOLES, handoff=("FRESH", "ok"), live=LIVE_OK,
                           now=NOW + timedelta(hours=1), state=state)
        self.assertFalse(second["due"])
        self.assertIn("suppressed", second["line"])

    def test_new_reason_set_pings_immediately(self):
        state = {"last_hash": "feed", "last_sent": NOW.strftime("%Y-%m-%d %H:%M:%S"),
                 "last_standing_sent": None, "history": []}
        d = OR.decide(feed=FEED_HOLES, handoff=("STALE", "2 problems: x"),
                      live=LIVE_OK, now=NOW + timedelta(hours=1), state=state)
        # urgent set grew (feed + handoff) → new hash → due despite cooldown.
        self.assertTrue(d["due"])
        self.assertEqual(sorted(r["key"] for r in d["urgent"]), ["feed", "handoff"])

    def test_standing_suppressed_within_week(self):
        state = {"last_hash": "standing", "last_sent": None,
                 "last_standing_sent": NOW.strftime("%Y-%m-%d %H:%M:%S"),
                 "history": []}
        d = OR.decide(feed=FEED_CLEAN, handoff=("FRESH", "ok"), live=LIVE_OK,
                      now=NOW + timedelta(days=2), state=state)
        self.assertFalse(d["due"])
        self.assertIn("suppressed", d["line"])

    def test_disabled_never_due(self):
        d = OR.decide(feed=FEED_HOLES, handoff=("STALE", "x"), live=LIVE_OK,
                      now=NOW, state=fresh_state(), enabled=False)
        self.assertFalse(d["due"])
        self.assertIn("disabled", d["line"])

    def test_digest_line_never_leaks_secret(self):
        d = OR.decide(feed=FEED_HOLES, handoff=("FRESH", "ok"), live=LIVE_OK,
                      now=NOW, state=fresh_state())
        self.assertNotIn("TELEGRAM", d["line"])
        self.assertNotIn("token", d["line"].lower())


class TestState(unittest.TestCase):
    def test_load_missing_is_empty(self):
        self.assertEqual(OR.load_state("/nonexistent/state.json")["history"], [])

    def test_save_and_load_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "state.json")
            state = fresh_state()
            d = OR.decide(feed=FEED_HOLES, handoff=("FRESH", "ok"), live=LIVE_OK,
                          now=NOW, state=state)
            OR.record_report(state, d, path)
            loaded = OR.load_state(path)
            self.assertEqual(loaded["last_hash"], d["hash"])
            self.assertEqual(len(loaded["history"]), 1)


if __name__ == "__main__":
    unittest.main()
