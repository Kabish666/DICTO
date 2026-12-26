
import unittest
import subprocess
import sys
import os
import json


class TestDICTOIntegration(unittest.TestCase):

    def run_module(self, file_path):
        result = subprocess.run(
            [sys.executable, file_path],
            capture_output=True,
            text=True,
            timeout=30
        )

        self.assertEqual(
            result.returncode,
            0,
            msg=result.stderr
        )

        return result.stdout

    def test_main_system(self):
        output = self.run_module("backend/main.py")

        self.assertIn("DICTO SYSTEM", output)
        self.assertIn("Final Detection:", output)

    def test_alert_system(self):
        output = self.run_module("backend/alert_manager.py")

        self.assertIn("DICTO ALERT MONITOR", output)
        self.assertTrue(os.path.exists("logs/alerts.json"))

        with open("logs/alerts.json", "r") as file:
            alerts = json.load(file)

        self.assertIsInstance(alerts, list)

    def test_response_system(self):
        output = self.run_module("backend/response_manager.py")

        self.assertIn("DICTO RESPONSE MANAGEMENT", output)
        self.assertTrue(
            os.path.exists("logs/response_actions.json")
        )

        with open("logs/response_actions.json", "r") as file:
            responses = json.load(file)

        self.assertIsInstance(responses, list)

        for response in responses:
            self.assertEqual(
                response["mode"],
                "SIMULATION_ONLY"
            )


if __name__ == "__main__":
    unittest.main()
