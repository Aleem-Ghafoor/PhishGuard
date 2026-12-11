import unittest
from unittest.mock import Mock, patch
import pandas as pd

from ml_engine import predictor


class PredictionThresholdTests(unittest.TestCase):

    def run_prediction(self, probability):
        fake_features = pd.DataFrame(
            [[0] * len(predictor.feature_columns)],
            columns=predictor.feature_columns
        )

        fake_model = Mock()
        fake_model.predict_proba.return_value = [[1 - probability, probability]]

        with patch.object(predictor, "model", fake_model), \
             patch.object(predictor, "extract_url_features", return_value=fake_features):

            return predictor.predict_url("https://example.com")

    def test_probability_above_threshold_is_phishing(self):
        result = self.run_prediction(0.8)
        self.assertEqual(result["prediction"], "Phishing")

    def test_probability_below_threshold_is_legitimate(self):
        result = self.run_prediction(0.2)
        self.assertEqual(result["prediction"], "Legitimate")

    def test_probability_equal_to_threshold_is_phishing(self):
        result = self.run_prediction(predictor.threshold)
        self.assertEqual(result["prediction"], "Phishing")


if __name__ == "__main__":
    unittest.main()