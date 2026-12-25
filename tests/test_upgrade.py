#!/usr/bin/env python3
"""Waydroid's "upgrade" with waydroid/patches/0007: Android comes back however the update ends.

Runs the patched upgrader.py itself; the rest of Waydroid is stand-ins.
Usage: python3 -I -B tests/test_upgrade.py [UPGRADER]   (default: the one in the newest out/ut-android-addon-*/)
"""
import importlib.util
import os
import pathlib
import signal
import subprocess
import sys
import types
import unittest
from unittest import mock

HERE = pathlib.Path(__file__).resolve().parent
FILE = pathlib.Path(sys.argv.pop(1)) if len(sys.argv) > 1 and not sys.argv[1].startswith("-") else max(
    HERE.parent.glob("out/ut-android-addon-*/tools/*/actions/upgrader.py"), key=lambda p: p.stat().st_mtime)


class Upgrade(unittest.TestCase):
    def setUp(self):
        self.did = []
        # The session program: a process that can be ended
        self.session = subprocess.Popen(["sleep", "60"])
        self.addCleanup(lambda: (self.session.kill(), self.session.wait()))
        tools = mock.MagicMock()
        tools.config.load.return_value = {"waydroid": dict.fromkeys(
            ("arch", "images_path", "vendor_type", "system_ota", "vendor_ota"), "x")}
        tools.config.defaults = {"lxc": "/", "preinstalled_images_paths": []}
        self.container = tools.helpers.ipc.DBusContainerService.return_value
        self.container.GetSession.return_value = {"pid": str(self.session.pid)}
        self.container.Stop.side_effect = lambda quit_session: self.did.append("stop")
        self.container.Start.side_effect = lambda session: self.did.append("start")
        self.get = tools.helpers.images.get
        self.get.side_effect = lambda args: self.did.append("get")
        self.status = tools.helpers.lxc.status
        self.status.return_value = "RUNNING"
        version = types.ModuleType("version")
        version.versiontuple = lambda v: (9,)
        modules = {"tools": tools, "tools.helpers": tools.helpers, "tools.config": tools.config,
                   "tools.helpers.version": version}
        patch = mock.patch.dict(sys.modules, modules)
        patch.start()
        self.addCleanup(patch.stop)
        for sig in (signal.SIGTERM, signal.SIGHUP):
            self.addCleanup(signal.signal, sig, signal.getsignal(sig))
        spec = importlib.util.spec_from_file_location("upgrader", FILE)
        self.upgrader = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.upgrader)
        self.upgrader.os = mock.Mock(wraps=os)
        self.upgrader.os.path.exists = lambda p: True
        self.args = types.SimpleNamespace(offline=False, work="/x")

    def upgrade(self):
        self.upgrader.upgrade(self.args)

    def ended(self):
        try:
            return self.session.wait(2) is not None
        except subprocess.TimeoutExpired:
            return False

    def test_works(self):
        self.upgrade()
        self.assertEqual(self.did, ["stop", "get", "start"])

    def test_was_stopped(self):
        self.status.return_value = "STOPPED"
        self.upgrade()
        self.assertEqual(self.did, ["get"])

    def test_no_connection(self):
        self.get.side_effect = ValueError("Failed to get system OTA channel")
        with self.assertRaisesRegex(ValueError, "OTA channel"):
            self.upgrade()
        self.assertEqual(self.did, ["stop", "start"])

    def test_interrupted(self):
        for sig, error in ((signal.SIGINT, KeyboardInterrupt), (signal.SIGTERM, SystemExit), (signal.SIGHUP, SystemExit)):
            with self.subTest(sig):
                self.did.clear()
                self.get.side_effect = lambda args: signal.raise_signal(sig)
                with self.assertRaises(error):
                    self.upgrade()
                self.assertEqual(self.did, ["stop", "start"])

    def test_does_not_start(self):
        self.container.Start.side_effect = RuntimeError("no")
        with self.assertLogs(level="ERROR"):
            self.upgrade()
        self.assertTrue(self.ended(), "the session has to end")

    def test_no_session(self):
        self.container.GetSession.return_value = {}
        self.container.Start.side_effect = RuntimeError("no")
        with self.assertLogs(level="ERROR"):
            self.upgrade()
        self.assertFalse(self.session.poll())


if __name__ == "__main__":
    unittest.main()
