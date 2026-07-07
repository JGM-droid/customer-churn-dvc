import csv
import os
import tempfile
import unittest

from src.generate_data import generate_churn_data
from src.train import evaluate, load_data, simple_train_test_split, train_simple_model


class TestTrainModule(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.csv_path = os.path.join(self.temp_dir.name, "customers.csv")
        generate_churn_data(60, self.csv_path, seed=42)
        self.rows = load_data(self.csv_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_data_reads_rows(self):
        self.assertGreater(len(self.rows), 0)
        self.assertIsInstance(self.rows[0], dict)

    def test_train_simple_model_returns_expected_keys(self):
        train_rows, _ = simple_train_test_split(self.rows[:], test_ratio=0.2, seed=42)
        model = train_simple_model(train_rows)

        self.assertIn("churn_rates_by_contract", model)
        self.assertIn("tenure_threshold", model)
        self.assertIn("charge_threshold", model)

    def test_evaluate_returns_required_metrics(self):
        train_rows, test_rows = simple_train_test_split(self.rows[:], test_ratio=0.2, seed=42)
        model = train_simple_model(train_rows)
        metrics = evaluate(model, test_rows)

        self.assertIn("accuracy", metrics)
        self.assertIn("precision", metrics)
        self.assertIn("recall", metrics)
        self.assertIn("test_size", metrics)

        self.assertIsInstance(metrics["test_size"], int)


if __name__ == "__main__":
    unittest.main()
