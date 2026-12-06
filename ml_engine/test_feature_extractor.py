
import unittest

from ml_engine.feature_extractor import (
    FEATURE_COLUMNS,
    extract_url_features,
)


class FeatureExtractorTests(unittest.TestCase):

    def setUp(self):
        self.url = "https://login.example.com/account"
        self.features = extract_url_features(self.url)

    def test_extracts_all_21_features(self):
        self.assertEqual(len(FEATURE_COLUMNS), 21)
        self.assertEqual(self.features.shape, (1, 21))
        self.assertEqual(
            list(self.features.columns),
            FEATURE_COLUMNS
        )

    def test_extracts_expected_https_and_domain_features(self):
        row = self.features.iloc[0]

        self.assertEqual(row["Has_HTTPS"], 1)
        self.assertEqual(row["Domain_Length"], 17)
        self.assertEqual(row["Subdomain_Count"], 1)
        self.assertEqual(row["URL_Depth"], 1)

    def test_detects_suspicious_words(self):
        row = self.features.iloc[0]

        self.assertEqual(row["Suspicious_Word_Count"], 2)


if __name__ == "__main__":
    unittest.main()
