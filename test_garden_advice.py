import subprocess
import sys
import unittest
from pathlib import Path

from garden_advice import generate_advice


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
        self.assertIn(
            "Water your plants regularly and provide some shade.", output)
        self.assertIn("Use fertiliser to encourage blooms.", output)

    def test_unsupported_values_report_fallbacks(self):
        output = self.run_advice("unknown", "tree")
        self.assertIn("No advice for this season.", output)
        self.assertIn("No advice for this type of plant.", output)
        self.assertIn("No plant recommendations for this season.", output)


class GardenAdviceTests(unittest.TestCase):
    def test_existing_advice_is_preserved(self):
        self.assertIn(
            "Water your plants regularly and provide some shade.\n"
            "Use fertiliser to encourage blooms.",
            generate_advice("summer", "flower"),
        )
        self.assertIn(
            "Protect your plants from frost with covers.\n"
            "Keep an eye out for pests!",
            generate_advice("winter", "vegetable"),
        )

    def test_recommendations_for_each_season(self):
        for season, example in (
            ("spring", "peas"),
            ("summer", "tomatoes"),
            ("autumn", "kale"),
            ("winter", "spinach"),
        ):
            with self.subTest(season=season):
                advice = generate_advice(season, "flower")
                self.assertIn(f"Plants to consider for {season}:", advice)
                self.assertIn(example, advice)
                self.assertIn("depending on your local climate", advice)

    def test_recommendations_can_exist_without_seasonal_advice(self):
        advice = generate_advice("spring", "tree")
        self.assertIn("No advice for this season.", advice)
        self.assertIn("No advice for this type of plant.", advice)
        self.assertIn("Plants to consider for spring:", advice)


if __name__ == "__main__":
    unittest.main()
