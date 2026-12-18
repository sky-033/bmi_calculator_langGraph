"""Unit tests for the sequential BMI Calculator LangGraph workflow."""

import unittest

from bmi_workflow import build_bmi_workflow


class TestBMIWorkflow(unittest.TestCase):
    """Verify BMI calculation and categorization across all categories."""

    def setUp(self) -> None:
        self.workflow = build_bmi_workflow()

    def test_overweight_example_from_tutorial(self) -> None:
        result = self.workflow.invoke({"weight_kg": 80, "height_m": 1.73})
        self.assertEqual(result["bmi"], 26.73)
        self.assertEqual(result["category"], "Overweight")

    def test_underweight(self) -> None:
        result = self.workflow.invoke({"weight_kg": 50, "height_m": 1.75})
        self.assertEqual(result["bmi"], 16.33)
        self.assertEqual(result["category"], "Underweight")

    def test_normal(self) -> None:
        result = self.workflow.invoke({"weight_kg": 68, "height_m": 1.75})
        self.assertEqual(result["bmi"], 22.2)
        self.assertEqual(result["category"], "Normal")

    def test_obese(self) -> None:
        result = self.workflow.invoke({"weight_kg": 100, "height_m": 1.75})
        self.assertEqual(result["bmi"], 32.65)
        self.assertEqual(result["category"], "Obese")

    def test_invalid_height_raises(self) -> None:
        with self.assertRaises(ValueError):
            self.workflow.invoke({"weight_kg": 70, "height_m": 0})


if __name__ == "__main__":
    unittest.main()
