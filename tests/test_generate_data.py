import csv
import os
import tempfile
import unittest

from src.generate_data import generate_churn_data


class TestGenerateData(unittest.TestCase):
    def test_generate_churn_data_creates_csv_with_expected_shape_and_columns(self):
        expected_columns = [
            "customer_id",
            "age",
            "gender",
            "tenure_months",
            "monthly_charges",
            "total_charges",
            "contract_type",
            "payment_method",
            "num_support_tickets",
            "churned",
        ]
        requested_rows = 25

        with tempfile.TemporaryDirectory() as tmp_dir:
            output_path = os.path.join(tmp_dir, "customers.csv")
            generate_churn_data(requested_rows, output_path, seed=123)

            self.assertTrue(os.path.exists(output_path), "CSV file was not created")

            with open(output_path, newline="") as f:
                reader = csv.DictReader(f)
                self.assertEqual(reader.fieldnames, expected_columns)
                rows = list(reader)

            self.assertEqual(len(rows), requested_rows)


if __name__ == "__main__":
    unittest.main()
