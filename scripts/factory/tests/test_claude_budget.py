"""Ngân sách ngày cho claude-backup.yml (scripts/claude-budget.py) — OFFLINE."""
import datetime as dt
import importlib.util
import json
import os
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
spec = importlib.util.spec_from_file_location('claude_budget', os.path.join(ROOT, 'scripts', 'claude-budget.py'))
cb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cb)

CFG = {'daily_usd': 20, 'per_run_usd': 10, 'min_run_usd': 0.5}


class ClaudeBudgetTest(unittest.TestCase):

    def test_repo_config_valid(self):
        cfg = cb.load_config()
        self.assertEqual(cfg['daily_usd'], 20)
        self.assertLessEqual(cfg['per_run_usd'], cfg['daily_usd'])

    def test_day_window_vietnam(self):
        start, end = cb.day_window(dt.datetime(2026, 12, 11, 20, 0, tzinfo=dt.timezone.utc), 7)
        # 20:00 UTC ngày 11 = 03:00 ngày 12 giờ VN -> ngày VN 12 bắt đầu 17:00 UTC ngày 11
        self.assertEqual(start, dt.datetime(2026, 12, 11, 17, 0, tzinfo=dt.timezone.utc))
        self.assertEqual(end - start, dt.timedelta(days=1))

    def test_spent_counts_missing_artifact_conservatively(self):
        runs = [{'id': 1, 'conclusion': 'success'}, {'id': 2, 'conclusion': 'failure'},
                {'id': 3, 'conclusion': 'skipped'}, {'id': 4, 'conclusion': None}]
        costs = {1: 3.25, 2: None}
        # run 2 mất artifact => 10; run 3 skipped => 0; run 4 là run hiện tại
        self.assertEqual(cb.spent_today(runs, costs, 4, 10), 13.25)

    def test_run_cap(self):
        self.assertEqual(cb.run_cap(CFG, 0), 10)
        self.assertEqual(cb.run_cap(CFG, 15.5), 4.5)
        self.assertIsNone(cb.run_cap(CFG, 19.6))
        self.assertIsNone(cb.run_cap(CFG, 25))

    def test_cost_from_execution(self):
        with tempfile.TemporaryDirectory() as d:
            ok = os.path.join(d, 'ok.json')
            with open(ok, 'w') as f:
                json.dump([{'type': 'system'}, {'type': 'result', 'total_cost_usd': 1.234}], f)
            cut = os.path.join(d, 'cut.json')
            with open(cut, 'w') as f:
                json.dump([{'type': 'system'}, {'type': 'assistant'}], f)
            self.assertEqual(cb.cost_from_execution(ok, 10), 1.234)
            self.assertEqual(cb.cost_from_execution(cut, 10), 10)       # dừng giữa chừng
            self.assertEqual(cb.cost_from_execution('', 0), 0)          # Claude chưa chạy
            self.assertEqual(cb.cost_from_execution(os.path.join(d, 'none.json'), 7.5), 7.5)


if __name__ == '__main__':
    unittest.main()
