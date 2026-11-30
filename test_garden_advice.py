"""
Tests for the gardening advice command-line interface and generator.
"""

import subprocess
import sys
import unittest
from pathlib import Path

from garden_advice import generate_advice


SCRIPT = Path(__file__).with_name("garden_advice.py")


class GardenAdviceCliTests(unittest.TestCase):
    """
    Test interactive input and output through the command-line interface.
    """

    def run_advice(self, season, plant_type):
        """
        Run the script with the given inputs and return its standard output.
        """

        result = subprocess.run(
            [sys.executable, str(SCRIPT)],
            input=f"{season}\n{plant_type}\n",
            text=True,
            capture_output=True,
            check=True,
        )
        return result.stdout

    def test_normalizes_and_uses_entered_values(self):
        """
        Accept mixed-case inputs with surrounding whitespace.
        """

        output = self.run_advice(" WINTER ", " Vegetable ")
        self.assertIn("Protect your plants from frost with covers.", output)
        self.assertIn("Keep an eye out for pests!", output)

    def test_summer_flower_advice_is_preserved(self):
        """
        Retain the original advice for summer flowers.
        """

        output = self.run_advice("summer", "flower")
        self.assertIn(
            "Water your plants regularly and provide some shade.", output)
        self.assertIn("Use fertiliser to encourage blooms.", output)

    def test_unsupported_values_report_fallbacks(self):
        """
        Report fallback messages for an unknown season and plant type.
        """

        output = self.run_advice("unknown", "tree")
        self.assertIn("No advice for this season.", output)
        self.assertIn("No advice for this type of plant.", output)
        self.assertIn("No plant recommendations for this season.", output)

    def test_fall_and_autumn_inputs_are_equivalent(self):
        """
        Treat fall as another name for autumn, including normalized input.
        """
        fall = self.run_advice(" FALL ", "flower")
        self.assertEqual(fall, self.run_advice("autumn", "flower"))
        self.assertIn("kale, spinach, and pansies", fall)


class GardenAdviceTests(unittest.TestCase):
    """
    Test advice generation and seasonal plant recommendations.
    """

    def test_existing_advice_is_preserved(self):
        """
        Retain existing advice for supported seasons and plant types.
        """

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
        """
        Provide climate-qualified plant recommendations for all seasons.
        """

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
        """
        Recommend spring plants even when seasonal advice is unavailable.
        """

        advice = generate_advice("spring", "tree")
        self.assertIn("No advice for this season.", advice)
        self.assertIn("No advice for this type of plant.", advice)
        self.assertIn("Plants to consider for spring:", advice)

    def test_fall_and_autumn_generate_the_same_advice(self):
        """Use the same season for direct calls to the advice generator."""
        self.assertEqual(
            generate_advice("fall", "flower"),
            generate_advice("autumn", "flower"),
        )


if __name__ == "__main__":
    unittest.main()
