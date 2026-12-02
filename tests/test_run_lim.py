from contextlib import ExitStack
import importlib.machinery
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import MagicMock, patch


launcher = Path(__file__).resolve().parents[1] / "scripts" / "run-lim"
loader = importlib.machinery.SourceFileLoader("run_lim", str(launcher))
run_lim = importlib.util.module_from_spec(importlib.util.spec_from_loader(loader.name, loader))
loader.exec_module(run_lim)


class BudgetTests(unittest.TestCase):
    def test_memory_preserves_reserve_and_rounds_down(self):
        gib = run_lim.GIB
        self.assertEqual(run_lim.budgets(10 * gib, 3 * gib + 1), (2 * gib, gib))
        self.assertEqual(run_lim.budgets(16 * gib, 12 * gib)[1], 6 * gib)
        self.assertEqual(run_lim.budgets(16 * gib, 8 * gib)[1], 4 * gib)
        self.assertLess(run_lim.budgets(16 * gib, 3 * gib)[1], run_lim.STEP)

    def test_cpu_cap_uses_available_affinity(self):
        with patch.object(run_lim.os, "sched_getaffinity", return_value={2, 3}):
            self.assertEqual(run_lim.quota_percent(), 50)
        with patch.object(run_lim.os, "sched_getaffinity", return_value=set(range(20))):
            self.assertEqual(run_lim.quota_percent(), 200)


class GuardTests(unittest.TestCase):
    def setUp(self):
        self.stack = ExitStack()
        self.addCleanup(self.stack.close)
        self.temp = self.stack.enter_context(tempfile.TemporaryDirectory())
        self.path = Path(self.temp) / "fixed-slot"
        self.stack.enter_context(patch.object(run_lim, "STATE", self.path))

    def fake_scope(self):
        scope = Path(self.temp) / "scope"
        scope.mkdir()
        (scope / "cgroup.kill").touch()
        return scope

    def test_host_lock_and_interrupted_cooldown(self):
        with run_lim.host_slot() as state_fd:
            self.assertTrue(run_lim.arm_cooldown(state_fd))
            run_lim.mark_idle(state_fd)
            with self.assertRaisesRegex(run_lim.Deferred, "owns the host slot"):
                with run_lim.host_slot():
                    self.fail("second launcher acquired the slot")
        with run_lim.host_slot() as state_fd:
            self.assertFalse(run_lim.arm_cooldown(state_fd))
        with run_lim.host_slot() as state_fd:
            self.assertTrue(run_lim.arm_cooldown(state_fd))

    def test_state_replacement_is_rejected(self):
        with run_lim.host_slot() as state_fd:
            self.path.rename(Path(self.temp) / "old-slot")
            self.path.mkdir(mode=0o700)
            with self.assertRaisesRegex(run_lim.Deferred, "host slot changed"):
                run_lim.verify_slot(state_fd)

    @patch.object(run_lim, "host_resources", return_value=(run_lim.GIB, (1, 1)))
    @patch.object(run_lim, "thermal_sample", return_value=({"package0": 79000}, {"cpu0": 1}))
    @patch.object(run_lim.time, "sleep")
    def test_cooldown_requires_six_stable_samples(self, sleep, thermal, _resources):
        run_lim.qualify_start(cooldown=True)
        self.assertEqual(thermal.call_count, 6)
        self.assertEqual([call.args for call in sleep.call_args_list], [(2,)] * 5)
        thermal.side_effect = [({"package0": 79000}, {"cpu0": 1}), ({"package0": 79000}, {"cpu0": 2})]
        with self.assertRaisesRegex(run_lim.Deferred, "throttle counters changed"):
            run_lim.qualify_start(cooldown=True)

    @patch.object(run_lim, "thermal_sample", return_value=({"package0": 79000}, {"cpu0": 1}))
    def test_monitor_stops_if_a_package_sensor_disappears(self, _thermal):
        worker = MagicMock()
        worker.poll.return_value = None
        worker.wait.side_effect = [subprocess.TimeoutExpired("bwrap", 2), 0]
        baseline = (frozenset({"package0", "package1"}), {"cpu0": 1})
        self.stack.enter_context(patch.object(run_lim, "verify_scope", return_value=self.fake_scope()))
        self.stack.enter_context(patch.object(run_lim.signal, "signal"))
        self.stack.enter_context(patch.object(run_lim, "qualify_start", return_value=(baseline, (1, 1), run_lim.GIB)))
        self.stack.enter_context(patch.object(run_lim.subprocess, "Popen", return_value=worker))
        self.stack.enter_context(patch.object(run_lim, "scope_empty_except_monitor", return_value=True))
        with self.assertRaisesRegex(run_lim.Deferred, "package sensor set changed"):
            run_lim.inside(200, run_lim.GIB, ["/usr/bin/true"])
        worker.kill.assert_called_once_with()
        self.assertFalse((self.path / "idle").exists())

    @patch.object(run_lim, "qualify_start", side_effect=run_lim.Deferred("thermal gate"))
    @patch.object(run_lim.subprocess, "Popen")
    def test_admission_failure_never_launches(self, launch, _qualify):
        scope = self.fake_scope()
        with patch.object(run_lim, "verify_scope", return_value=scope), patch.object(run_lim.signal, "signal"):
            with self.assertRaisesRegex(run_lim.Deferred, "thermal gate"):
                run_lim.inside(200, run_lim.GIB, ["/usr/bin/true"])
        launch.assert_not_called()
        self.assertFalse((self.path / "idle").exists())

    def test_failed_process_tree_stop_uses_cgroup_kill(self):
        worker = MagicMock()
        worker.poll.return_value = None
        worker.wait.side_effect = subprocess.TimeoutExpired("bwrap", 1)
        with patch.object(run_lim.os, "write", return_value=1) as write, patch.object(
            run_lim.select, "select", return_value=([], [2], [])
        ):
            run_lim.stop(Path("/scope"), 123, worker, "package sensor set changed")
        worker.kill.assert_called_once_with()
        self.assertEqual([call.args for call in write.call_args_list], [
            (2, b"run-lim: stopping workload: package sensor set changed\n"), (123, b"1"),
        ])


if __name__ == "__main__":
    unittest.main()
