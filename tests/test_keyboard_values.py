import importlib.util
from pathlib import Path
import unittest

MODULE = Path(__file__).resolve().parents[1] / "tools" / "keyboard_values.py"
spec = importlib.util.spec_from_file_location("keyboard_values", MODULE)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

class KeyboardValueTests(unittest.TestCase):
    def test_full_chromatic_range(self):
        rows = list(mod.rows())
        self.assertEqual(len(rows), 20)
        self.assertEqual(rows[0]["note"], "A3")
        self.assertEqual(rows[-1]["note"], "E5")
        self.assertEqual([int(r["midi"]) for r in rows], list(range(57, 77)))

    def test_nominal_resistor_combinations_are_precise(self):
        errors = [abs(float(r["model_error_cents"])) for r in mod.rows()]
        self.assertLess(max(errors), 0.7)

    def test_a3_and_e5_match_standard_555_frequency_model(self):
        rows = list(mod.rows())
        self.assertAlmostEqual(float(rows[0]["model_hz"]), 220.0, delta=0.2)
        self.assertAlmostEqual(float(rows[-1]["model_hz"]), 659.25511, delta=0.2)

    def test_frequencies_increase(self):
        freqs = [float(r["model_hz"]) for r in mod.rows()]
        self.assertTrue(all(a < b for a, b in zip(freqs, freqs[1:])))

    def test_alternate_tuning_reference(self):
        rows = list(mod.rows(442.0))
        self.assertAlmostEqual(float(rows[12]["target_hz"]), 442.0, places=4)

if __name__ == "__main__":
    unittest.main()
