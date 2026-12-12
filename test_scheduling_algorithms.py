import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from scheduling_algorithms import (
    InputValidationError, fcfs, sjf, srtf, round_robin, run_all
)


SAMPLE = [
    {"pid": "P1", "at": 0, "bt": 5},
    {"pid": "P2", "at": 1, "bt": 3},
    {"pid": "P3", "at": 2, "bt": 1},
]


class SchedulingTests(unittest.TestCase):
    def test_fcfs_completion_times(self):
        result = fcfs(SAMPLE)
        self.assertEqual({r["pid"]: r["ct"] for r in result["results"]},
                         {"P1": 5, "P2": 8, "P3": 9})

    def test_sjf_completion_times(self):
        result = sjf(SAMPLE)
        self.assertEqual({r["pid"]: r["ct"] for r in result["results"]},
                         {"P1": 5, "P3": 6, "P2": 9})

    def test_srtf_completion_times(self):
        result = srtf(SAMPLE)
        self.assertEqual({r["pid"]: r["ct"] for r in result["results"]},
                         {"P1": 9, "P2": 5, "P3": 3})

    def test_round_robin_returns_all_processes(self):
        result = round_robin(SAMPLE, 2)
        self.assertEqual(len(result["results"]), 3)
        self.assertTrue(all(r["ct"] >= r["at"] + r["bt"] for r in result["results"]))

    def test_idle_time_is_recorded(self):
        result = fcfs([
            {"pid": "P1", "at": 3, "bt": 2},
            {"pid": "P2", "at": 8, "bt": 1},
        ])
        self.assertIn(("IDLE", 0, 3), result["gantt"])
        self.assertIn(("IDLE", 5, 8), result["gantt"])

    def test_negative_arrival_rejected(self):
        with self.assertRaises(InputValidationError):
            fcfs([{"pid": "P1", "at": -1, "bt": 2}])

    def test_zero_burst_rejected(self):
        with self.assertRaises(InputValidationError):
            fcfs([{"pid": "P1", "at": 0, "bt": 0}])

    def test_nonpositive_quantum_rejected(self):
        with self.assertRaises(InputValidationError):
            round_robin(SAMPLE, 0)

    def test_duplicate_pid_rejected(self):
        with self.assertRaises(InputValidationError):
            fcfs([{"pid": "P1", "at": 0, "bt": 2},
                  {"pid": "P1", "at": 1, "bt": 3}])

    def test_run_all_contains_four_algorithms(self):
        results = run_all(SAMPLE, 2)
        self.assertEqual(set(results), {"FCFS", "SJF", "SRTF", "Round Robin"})


if __name__ == "__main__":
    unittest.main()
