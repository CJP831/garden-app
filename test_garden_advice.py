import subprocess
import sys
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("garden_advice.py")


class GardenAdviceCliTests(unittest.TestCase):
    def run_advice(self, season, plant_type):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            input=f"{season}\n{plant_type}\n",
            text=True,
            capture_output=True,
            check=True,
        )
        return result.stdout

    def test_normalizes_and_uses_entered_values(self):
        output = self.run_advice(" WINTER ", " Vegetable ")
        self.assertIn("Protect your plants from frost with covers.", output)
        self.assertIn("Keep an eye out for pests!", output)

    def test_summer_flower_advice_is_preserved(self):
        output = self.run_advice("summer", "flower")
        self.assertIn("Water your plants regularly and provide some shade.", output)
        self.assertIn("Use fertiliser to encourage blooms.", output)

    def test_unsupported_values_report_fallbacks(self):
        output = self.run_advice("spring", "tree")
        self.assertIn("No advice for this season.", output)
        self.assertIn("No advice for this type of plant.", output)


if __name__ == "__main__":
    unittest.main()
