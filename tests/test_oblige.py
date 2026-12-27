import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from oblige import DoomLevelGenerator


class GeneratorTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.output = Path(temp.name)
        self.generator = DoomLevelGenerator(seed=123)

    # The installed generator must also run without the build toolchain on PATH.
    @patch.dict("os.environ", {"PATH": ""})
    def test_generate_doom2(self):
        self.generator.set_config({"engine": "vizdoom", "size": "micro", "export_map": 1})
        path = self.output / "a level $HOME"
        self.assertEqual(self.generator.generate(path), 1)
        wad = path.with_suffix(".wad").read_bytes()
        self.assertEqual(wad[:4], b"PWAD")
        self.assertIn(b"MAP01\x00", wad)
        self.assertTrue((self.output / "debug" / "MAP01.map").is_file())
        config = path.with_suffix(".txt").read_text(encoding="utf-8")
        self.assertIn("seed = 123\n", config)
        self.assertIn("engine = zdoom\n", config)
        self.assertEqual(self.generator.get_config()["engine"], "vizdoom")

    def test_generate_doom(self):
        self.generator.set_config({"game": "doom", "length": "few"})
        path = self.output / "episode.wad"
        with redirect_stdout(StringIO()) as log:
            self.assertEqual(self.generator.generate(str(path), verbose=True), 4)
        self.assertIn("Making E1M4", log.getvalue())
        self.assertIn(b"E1M4\x00", path.read_bytes())
        self.assertEqual(self.generator.get_config()["game"], "doom")

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            self.generator.set_config({"unknown": 1})
        with self.assertRaises(ValueError):
            self.generator.set_config({"size": "unknown"})
        with self.assertRaises(ValueError):
            self.generator.generate(self.output)

    @patch("subprocess.run")
    def test_generator_failure(self, run):
        run.return_value.returncode = 3
        run.return_value.stdout = ""
        run.return_value.stderr = "Failed to write WAD"
        with self.assertRaisesRegex(RuntimeError, "Failed to write WAD"):
            self.generator.generate(self.output / "failed.wad")
