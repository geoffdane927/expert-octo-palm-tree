import importlib.util
from pathlib import Path
import unittest

MODULE = Path(__file__).resolve().parents[1] / "tools" / "pitch_table.py"
spec = importlib.util.spec_from_file_location("pitch_table", MODULE)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class PitchTableTests(unittest.TestCase):
    def test_twenty_chromatic_notes(self):
        data = list(mod.rows(10.0))
        self.assertEqual(len(data), 20)
        self.assertEqual(data[0]["note"], "A3")
        self.assertEqual(data[-1]["note"], "E5")
        self.assertEqual([x["midi"] for x in data], list(range(57, 77)))

    def test_a3_and_a4_reference(self):
        data = list(mod.rows(10.0))
        self.assertAlmostEqual(float(data[0]["target_hz"]), 220.0, places=3)
        self.assertAlmostEqual(float(data[12]["target_hz"]), 440.0, places=3)

    def test_resistance_decreases_with_pitch(self):
        values = [float(x["nearest_e192_ohms"]) for x in mod.rows(10.0)]
        self.assertTrue(all(a > b for a, b in zip(values, values[1:])))

if __name__ == "__main__":
    unittest.main()
