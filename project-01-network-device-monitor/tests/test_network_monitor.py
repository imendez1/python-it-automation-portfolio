"""
Project 01 - Network Device Availability Monitor

Purpose:
Automated unit testing for network device monitoring,
IP validation, inventory loading, and report generation.
"""

# Import standard library modules
import unittest
import csv
import tempfile
import subprocess

from pathlib import Path
from unittest.mock import patch, MagicMock

# Import application functions
from network_monitor import (
    load_devices,
    validate_ip,
    ping_device,
    generate_report
)


# Define unit testing class
class TestNetworkMonitor(unittest.TestCase):

    # Test successful device inventory loading
    def test_load_devices(self):

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "devices.csv"

            file_path.write_text(
                "device_name,ip_address,device_type\n"
                "Localhost,127.0.0.1,Workstation\n"
                "Test-Device,127.0.0.2,Test Device\n",
                encoding="utf-8"
            )

            devices = load_devices(file_path)

            self.assertEqual(len(devices), 2)
            self.assertEqual(
                devices[0]["device_name"], "Localhost"
            )
            self.assertEqual(
                devices[0]["ip_address"], "127.0.0.1"
            )
            self.assertEqual(
                devices[0]["device_type"], "Workstation"
            )

    # Test valid IPv4 address
    def test_validate_ip_valid_ipv4(self):
        self.assertTrue(validate_ip("127.0.0.1"))

    # Test valid IPv6 address
    def test_validate_ip_valid_ipv6(self):
        self.assertTrue(validate_ip("::1"))

    # Test invalid IP address
    def test_validate_ip_invalid(self):
        self.assertFalse(validate_ip("999.999.999.999"))

    # Test empty IP address
    def test_validate_ip_empty(self):
        self.assertFalse(validate_ip(""))

    # Test non-IP address text
    def test_validate_ip_text(self):
        self.assertFalse(validate_ip("invalid-ip"))

    # Test reachable network device
    @patch("network_monitor.subprocess.run")
    def test_ping_device_reachable(self, mock_run):

        mock_run.return_value = MagicMock(
            returncode=0,
            stdout="Reply from 127.0.0.1: bytes=32 time<1ms TTL=128"
        )

        self.assertEqual(
            ping_device("127.0.0.1"), "Reachable"
        )

        mock_run.assert_called_once()

    # Test unreachable network device
    @patch("network_monitor.subprocess.run")
    def test_ping_device_unreachable(self, mock_run):

        mock_run.return_value = MagicMock(
            returncode=1,
            stdout="Request timed out."
        )

        self.assertEqual(
            ping_device("127.0.0.1"), "Unreachable"
        )

        mock_run.assert_called_once()

    # Test invalid IP address without executing ping
    @patch("network_monitor.subprocess.run")
    def test_ping_device_invalid_ip(self, mock_run):

        self.assertEqual(
            ping_device("999.999.999.999"),
            "Invalid IP Address"
        )

        mock_run.assert_not_called()

    # Test ping command timeout
    @patch("network_monitor.subprocess.run")
    def test_ping_device_timeout(self, mock_run):

        mock_run.side_effect = subprocess.TimeoutExpired(
            cmd="ping",
            timeout=5
        )

        self.assertEqual(
            ping_device("127.0.0.1"), "Timeout"
        )

        mock_run.assert_called_once()

    # Test ping command execution error
    @patch("network_monitor.subprocess.run")
    def test_ping_device_error(self, mock_run):

        mock_run.side_effect = OSError(
            "Unable to execute ping command"
        )

        self.assertEqual(
            ping_device("127.0.0.1"), "Error"
        )

        mock_run.assert_called_once()

    # Test successful CSV report generation
    def test_generate_report(self):

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = Path(temp_dir) / "reports" / "availability_report.csv"

            results = [
                {
                    "timestamp": "2026-12-13 23:00:00",
                    "device_name": "Localhost",
                    "ip_address": "127.0.0.1",
                    "device_type": "Workstation",
                    "ip_validation": "Valid",
                    "availability_status": "Reachable"
                }
            ]

            generate_report(results, file_path)

            self.assertTrue(file_path.is_file())

            with open(
                file_path,
                mode="r",
                encoding="utf-8",
                newline=""
            ) as csv_file:
                reader = csv.DictReader(csv_file)
                rows = list(reader)

                self.assertEqual(
                    reader.fieldnames,
                    list(results[0].keys())
                )

            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0], results[0])

# Execute unit tests
if __name__ == "__main__":
    unittest.main()