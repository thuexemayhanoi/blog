#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ISS-16: kiểm tra chỉ-đọc production (Pages) có chạy đúng đầu main + Quality gate kích hoạt khi đổi assets/**.

Chạy: python3 scripts/factory/tests/test_pages_sync.py (từ gốc repository). Không mạng: dùng --fixture/--now.
"""
import datetime as dt
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SCRIPT = os.path.join(ROOT, 'scripts', 'factory', 'check-pages-sync.py')
WD = os.path.join(ROOT, '.github', 'workflows', 'production-watchdog.yml')
QG = os.path.join(ROOT, '.github', 'workflows', 'quality-gate.yml')


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


PS = load(SCRIPT, 'check_pages_sync')
GS = load(os.path.join(ROOT, 'scripts', 'factory', 'gate-scope.py'), 'gate_scope')
NOW = dt.datetime(2026, 11, 30, 12, 0, tzinfo=dt.timezone.utc)
A, B = 'a' * 40, 'b' * 40


def ago(minutes):
    return NOW - dt.timedelta(minutes=minutes)


class TestDecide(unittest.TestCase):
    def test_same_commit_is_sync(self):
        self.assertEqual(PS.decide(A, 'built', A, ago(500), NOW)[0], 'SYNC')

    def test_new_main_inside_grace_is_pending(self):
        self.assertEqual(PS.decide(A, 'built', B, ago(20), NOW)[0], 'PENDING')

    def test_building_is_pending_even_after_grace(self):
        self.assertEqual(PS.decide(A, 'building', B, ago(300), NOW)[0], 'PENDING')

    def test_old_main_not_deployed_is_stale(self):
        v, msg = PS.decide(A, 'built', B, ago(61), NOW)
        self.assertEqual(v, 'STALE')
        self.assertIn(A[:8], msg)
        self.assertIn(B[:8], msg)

    def test_errored_build_after_grace_is_stale(self):
        self.assertEqual(PS.decide(A, 'errored', B, ago(120), NOW)[0], 'STALE')

    def test_failed_build_on_main_is_not_sync(self):
        # Codex review PR #230: build mới nhất nhắm đúng main nhưng lỗi => production vẫn ở commit cũ
        self.assertEqual(PS.decide(B, 'errored', B, ago(20), NOW)[0], 'PENDING')
        v, msg = PS.decide(B, 'errored', B, ago(90), NOW)
        self.assertEqual(v, 'STALE')
        self.assertIn('THẤT BẠI', msg)
        self.assertEqual(PS.decide(B, 'failure', B, ago(90), NOW)[0], 'STALE')
        self.assertEqual(PS.decide(B, 'built', B, ago(90), NOW)[0], 'SYNC')

    def test_missing_data_is_unknown_not_alarm(self):
        self.assertEqual(PS.decide(None, None, B, ago(500), NOW)[0], 'UNKNOWN')
        self.assertEqual(PS.decide(A, 'built', None, None, NOW)[0], 'UNKNOWN')
        self.assertEqual(PS.decide(A, 'built', B, None, NOW)[0], 'UNKNOWN')


class TestCli(unittest.TestCase):
    def run_fixture(self, data, *extra):
        with tempfile.NamedTemporaryFile('w', suffix='.json', delete=False) as f:
            json.dump(data, f)
        try:
            env = {k: v for k, v in os.environ.items() if k not in ('GITHUB_STEP_SUMMARY',)}
            r = subprocess.run([sys.executable, SCRIPT, '--fixture', f.name, '--now', '2026-11-30T12:00:00Z', *extra],
                               capture_output=True, text=True, env=env)
        finally:
            os.unlink(f.name)
        return r.returncode, json.loads(r.stdout.splitlines()[0])

    def test_stale_exits_1_sync_and_unknown_exit_0(self):
        rc, out = self.run_fixture({'deployed_sha': A, 'build_status': 'built', 'main_sha': B, 'main_date': '2026-11-30T09:00:00Z'})
        self.assertEqual((rc, out['verdict']), (1, 'STALE'))
        rc, out = self.run_fixture({'deployed_sha': B, 'build_status': 'built', 'main_sha': B, 'main_date': '2026-11-30T09:00:00Z'})
        self.assertEqual((rc, out['verdict']), (0, 'SYNC'))
        rc, out = self.run_fixture({'deployed_sha': None, 'main_sha': B, 'main_date': '2026-11-30T09:00:00Z'})
        self.assertEqual((rc, out['verdict']), (0, 'UNKNOWN'))

    def test_grace_minutes_flag(self):
        data = {'deployed_sha': A, 'build_status': 'built', 'main_sha': B, 'main_date': '2026-11-30T11:30:00Z'}  # 30 phút trước
        self.assertEqual(self.run_fixture(data)[1]['verdict'], 'PENDING')
        self.assertEqual(self.run_fixture(data, '--grace-minutes', '20')[1]['verdict'], 'STALE')

    def test_script_is_read_only(self):
        s = open(SCRIPT, encoding='utf-8').read()
        for bad in ("method='POST'", 'method="POST"', "'PUT'", "'PATCH'", "'DELETE'", 'subprocess', 'git push'):
            self.assertNotIn(bad, s, 'check-pages-sync phải chỉ đọc: %s' % bad)


class TestWiring(unittest.TestCase):
    def test_watchdog_runs_pages_sync_read_only(self):
        y = open(WD, encoding='utf-8').read()
        self.assertIn('scripts/factory/check-pages-sync.py', y)
        self.assertIn('pages: read', y)
        self.assertIn('contents: read', y)
        for bad in ('pages: write', 'contents: write', 'deployments: write', 'id-token: write'):
            self.assertNotIn(bad, y)

    def test_quality_gate_triggers_on_assets_as_full(self):
        y = open(QG, encoding='utf-8').read()
        self.assertEqual(y.count("'assets/**'"), 2, 'push + pull_request đều phải có assets/**')
        self.assertEqual(GS.classify(['assets/js/main.js'])[0], 'full')
        self.assertEqual(GS.classify(['assets/css/style.css', '_posts/x.md'])[0], 'full')


if __name__ == '__main__':
    unittest.main(verbosity=2)
