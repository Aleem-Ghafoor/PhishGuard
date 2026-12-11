from unittest.mock import patch

from django.core.cache import cache
from django.test import SimpleTestCase, TestCase

from scanner.validation import validate_url


class URLValidationTests(SimpleTestCase):
    def test_accepts_http_and_https_urls(self):
        self.assertEqual(validate_url("https://example.com")[0], True)
        self.assertEqual(validate_url("http://example.com/path")[0], True)

    def test_rejects_missing_scheme(self):
        self.assertFalse(validate_url("example.com")[0])

    def test_rejects_non_http_scheme(self):
        self.assertFalse(validate_url("ftp://example.com")[0])

    def test_rejects_non_numeric_port(self):
        self.assertFalse(validate_url("https://example.com:abc")[0])

    def test_rejects_port_out_of_range(self):
        self.assertFalse(validate_url("https://example.com:99999")[0])

    def test_rejects_empty_port(self):
        self.assertFalse(validate_url("https://example.com:")[0])

    def test_rejects_whitespace(self):
        self.assertFalse(validate_url("https://example.com/a b")[0])

# yaha humna jo testing ke ha 
    def test_rejects_non_string_input(self):
        self.assertEqual(
            validate_url(None),
            (False, "Please enter a URL.")
        )

    def test_rejects_empty_input(self):
        self.assertEqual(
            validate_url(""),
            (False, "Please enter a URL.")
        )

    def test_rejects_whitespace_only_input(self):
        self.assertEqual(
            validate_url("   "),
            (False, "Please enter a URL.")
        )

    def test_rejects_missing_hostname(self):
        self.assertEqual(
            validate_url("https:///path"),
            (False, "Please enter a valid URL.")
        )

    def test_handles_url_parsing_value_error(self):
        self.assertEqual(
            validate_url("http://[::1"),
            (False, "Invalid URL format or port number.")
        )



class ScanAPITests(TestCase):
    def setUp(self):
        cache.clear()

    @patch("scanner.views.scan_url")
    def test_scan_api_returns_model_result(self, mock_scan_url):
        mock_scan_url.return_value = {
            "url": "https://example.com",
            "prediction": "Legitimate",
            "phishing_probability": 0.12,
            "threshold": 0.5,
        }

        response = self.client.post(
            "/scanner/scan_api/",
            {"url": "https://example.com"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["success"])
        self.assertEqual(response.json()["result"]["prediction"], "Legitimate")
        mock_scan_url.assert_called_once_with("https://example.com")

    @patch("scanner.views.scan_url")
    def test_scan_api_limits_requests_per_client(self, mock_scan_url):
        mock_scan_url.return_value = {
            "url": "https://example.com",
            "prediction": "Legitimate",
            "phishing_probability": 0.12,
            "threshold": 0.5,
        }

        for _ in range(10):
            response = self.client.post(
                "/scanner/scan_api/",
                {"url": "https://example.com"},
            )
            self.assertEqual(response.status_code, 200)

        response = self.client.post(
            "/scanner/scan_api/",
            {"url": "https://example.com"},
        )

        self.assertEqual(response.status_code, 429)
        self.assertFalse(response.json()["success"])
        self.assertEqual(mock_scan_url.call_count, 10)

    @patch("scanner.views.scan_url", side_effect=RuntimeError("model unavailable"))
    def test_scan_api_logs_internal_errors_and_returns_generic_message(self, mock_scan_url):
        with self.assertLogs("scanner.views", level="ERROR"):
            response = self.client.post(
                "/scanner/scan_api/",
                {"url": "https://example.com"},
            )

        self.assertEqual(response.status_code, 500)
        self.assertEqual(
            response.json()["message"],
            "Something went wrong while scanning. Please try again.",
        )

    def test_scan_api_returns_400_for_invalid_url(self):
        with patch("scanner.views.scan_url") as mock_scan_url:
            response = self.client.post(
                "/scanner/scan_api/",
                {"url": "invalid-url"},
            )

        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()["success"])
        self.assertIn("message", response.json())
        mock_scan_url.assert_not_called()


class ScanHistoryAPITests(TestCase):
    def setUp(self):
        cache.clear()

    def create_user(self, email):
        from accounts.models import CustomUser

        user = CustomUser(
            email=email,
            first_name="Test",
            last_name="User",
            is_active=True,
        )
        user.set_password("StrongPass!482")
        user.save()
        return user

    def test_scan_api_rejects_get_request(self):
        response = self.client.get("/scanner/scan_api/")
        self.assertEqual(response.status_code, 405)

    @patch("scanner.views.scan_url")
    def test_authenticated_scan_is_saved_to_history(self, mock_scan_url):
        from scanner.models import ScanHistory

        user = self.create_user("scanner@example.com")
        self.client.force_login(user)

        mock_scan_url.return_value = {
            "url": "https://example.com",
            "prediction": "Legitimate",
            "phishing_probability": 0.12,
            "threshold": 0.5,
        }

        response = self.client.post(
            "/scanner/scan_api/",
            {"url": "https://example.com"},
        )

        self.assertEqual(response.status_code, 200)
        scan = ScanHistory.objects.get()
        self.assertEqual(scan.user, user)
        self.assertEqual(scan.url, "https://example.com")

    def test_scan_history_belongs_to_correct_user(self):
        from scanner.models import ScanHistory

        user1 = self.create_user("user1@example.com")
        user2 = self.create_user("user2@example.com")

        scan = ScanHistory.objects.create(
            user=user1,
            url="https://user1.example.com",
            prediction="Legitimate",
            phishing_probability=0.1,
        )

        self.assertEqual(scan.user, user1)
        self.assertNotEqual(scan.user, user2)

    def test_user_can_only_retrieve_own_scan_history(self):
        from scanner.models import ScanHistory

        user1 = self.create_user("user1@example.com")
        user2 = self.create_user("user2@example.com")

        ScanHistory.objects.create(
            user=user1,
            url="https://user1.example.com",
            prediction="Legitimate",
            phishing_probability=0.1,
        )
        ScanHistory.objects.create(
            user=user2,
            url="https://user2.example.com",
            prediction="Phishing",
            phishing_probability=0.9,
        )

        self.client.force_login(user1)
        response = self.client.get("/scanner/history/api/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["total_count"], 1)
        self.assertEqual(
            response.json()["scans"][0]["url"],
            "https://user1.example.com",
        )

    def test_scan_history_is_ordered_newest_first(self):
        from scanner.models import ScanHistory

        user = self.create_user("history@example.com")

        older = ScanHistory.objects.create(
            user=user,
            url="https://older.example.com",
            prediction="Legitimate",
            phishing_probability=0.1,
        )
        newer = ScanHistory.objects.create(
            user=user,
            url="https://newer.example.com",
            prediction="Phishing",
            phishing_probability=0.9,
        )

        self.client.force_login(user)
        response = self.client.get("/scanner/history/api/")

        self.assertEqual(response.status_code, 200)
        scans = response.json()["scans"]

        self.assertEqual(scans[0]["url"], newer.url)
        self.assertEqual(scans[1]["url"], older.url)


class ScannerServiceTests(SimpleTestCase):

    @patch("scanner.services.predict_url")
    def test_scan_url_returns_prediction_result(self, mock_predict_url):

        expected_result = {
            "url": "https://example.com",
            "prediction": "Legitimate",
            "phishing_probability": 0.12,
            "threshold": 0.5,
        }

        mock_predict_url.return_value = expected_result

        from scanner.services import scan_url

        result = scan_url("https://example.com")

        self.assertEqual(result, expected_result)
        mock_predict_url.assert_called_once_with("https://example.com")


