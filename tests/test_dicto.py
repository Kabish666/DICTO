
import unittest
import os

from backend.device_profile import get_device_profile
from backend.risk_engine import calculate_risk
from backend.ml_detector import predict_event


class TestDeviceProfile(unittest.TestCase):

    def test_device_information(self):
        profile = get_device_profile()

        self.assertIn("device_name", profile)
        self.assertIn("operating_system", profile)
        self.assertIn("os_version", profile)
        self.assertIn("architecture", profile)

    def test_device_id(self):
        profile = get_device_profile()

        self.assertEqual(len(profile["device_id"]), 8)


class TestRiskEngine(unittest.TestCase):

    def test_normal_access(self):
        score, level = calculate_risk("normal_access")

        self.assertTrue(0 <= score <= 100)
        self.assertEqual(level, "LOW")

    def test_failed_login(self):
        score, level = calculate_risk("failed_login")

        self.assertTrue(0 <= score <= 100)
        self.assertEqual(level, "MEDIUM")

    def test_decoy_access(self):
        score, level = calculate_risk("decoy_access")

        self.assertTrue(0 <= score <= 100)
        self.assertEqual(level, "HIGH")


@unittest.skipUnless(
    os.path.exists("models/dicto_random_forest.joblib"),
    "Trained model not found"
)
class TestMachineLearning(unittest.TestCase):

    def test_normal_event(self):
        result = predict_event(0, 0, 0, 1)

        self.assertEqual(result, "NORMAL")

    def test_suspicious_event(self):
        result = predict_event(4, 0, 0, 6)

        self.assertEqual(result, "SUSPICIOUS")

    def test_decoy_event(self):
        result = predict_event(0, 0, 1, 1)

        self.assertEqual(result, "SUSPICIOUS")


if __name__ == "__main__":
    unittest.main()
