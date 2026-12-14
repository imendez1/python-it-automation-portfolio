"""
Project 01 - Network Device Availability Monitor

Purpose:
Automate network device reachability monitoring,
logging, and availability reporting.
"""


# Import standard library modules
import csv
import subprocess
import ipaddress
import logging

from datetime import datetime
from pathlib import Path


#Define project directory paths
BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"


# Define file paths
DEVICES_FILE = DATA_DIR / "devices.csv"
REPORT_FILE = REPORTS_DIR / "availability_report.csv"
LOG_FILE = LOGS_DIR / "monitor.log"


# Read nework device inventory
def load_devices(file_path):
    devices = []

    with open(file_path, mode="r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            devices.append(row)

    return devices


# Validate device IP Address
def validate_ip(ip_address):
    try:
        ipaddress.ip_address(ip_address)
        return True
    except ValueError:
        return False


# Check network device reachability
def ping_device(ip_address):
    if not validate_ip(ip_address):
        return "Invalid IP Address"

    try:
        result = subprocess.run(
            ["ping", "-n", "1", "-w", "1000", ip_address],
            capture_output=True,
            text=True,
            timeout=5
        )

        if result.returncode == 0 and "TTL=" in result.stdout.upper():
            return "Reachable"
        else:
            return "Unreachable"

    except subprocess.TimeoutExpired:
        return "Timeout"

    except OSError:
        return "Error"

# Generate device availability report
def generate_report(results, file_path):
    file_path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "timestamp",
        "device_name",
        "ip_address",
        "device_type",
        "ip_validation",
        "availability_status"
    ]

    with open(file_path, mode="w", encoding="utf-8", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)


# Configure application logging
def setup_logging():
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=LOG_FILE,
        level=logging.INFO,
        format="%(asctime)s |%(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8"
    )


# Verify project paths
if __name__ == "__main__":
    setup_logging()
    logging.info("Network monitoring started")

    print("Network Device Availability Monitor")
    print("-" * 45)

    print(f"Project directory: {BASE_DIR}")
    print(f"Device inventory: {DEVICES_FILE}")
    print(f"Report file: {REPORT_FILE}")
    print(f"Log file: {LOG_FILE}")

    print(f"\nDevice inventory exists: {DEVICES_FILE.is_file()}")
    print(f"Reports directory exists: {REPORTS_DIR.is_dir()}")
    print(f"Logs directory exists: {LOGS_DIR.is_dir()}")

    # Load and display device inventory
    try:
        devices = load_devices(DEVICES_FILE)
        logging.info(f"Loaded {len(devices)} devices from inventory")

    except FileNotFoundError:
        logging.error(f"Devices inventory file not found: {DEVICES_FILE}")
        print("ERROR: Device inventory file not found.")
        raise SystemExit(1)

    except OSError as error:
        logging.error(f"Unable to read device inventory: {error}")
        print("ERROR: Unable to read device inventory.")
        raise SystemExit(1)

    print("\nNetwork Device Inventory")
    print("-" * 45)
    print(f"Total devices loaded: {len(devices)}\n")

    # Collect device monitoring results
    results = []

    for device in devices:
        print(f"Device Name: {device['device_name']}")
        print(f"IP Address: {device['ip_address']}")
        print(f"Device Type: {device['device_type']}")

        if validate_ip(device["ip_address"]):
            ip_validation = "Valid"
        else:
            ip_validation = "Invalid"

        print(f"IP Validation: {ip_validation}")

        status = ping_device(device["ip_address"])
        print(f"Availability Status: {status}")

        # Log individual device monitoring results
        if status == "Reachable":
            logging.info(
                f"{device['device_name']} ({device['ip_address']}) - {status}"
            )
        elif status == "Error":
            logging.error(
                f"{device['device_name']} ({device['ip_address']}) - {status}"
            )
        else:
            logging.warning(
                f"{device['device_name']} ({device['ip_address']}) - {status}"
            )

        # Store device monitoring results
        results.append({
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "device_name": device["device_name"],
            "ip_address": device["ip_address"],
            "device_type": device["device_type"],
            "ip_validation": ip_validation,
            "availability_status": status
        })

        print("-" * 45)

    # Generate CSV availability report
    try:
        generate_report(results, REPORT_FILE)

        logging.info(f"Availability report generated: {REPORT_FILE}")
        logging.info(f"Total records exported: {len(results)}")

    except (OSError, csv.Error) as error:
        logging.error(f"Unable to generate availability report: {error}")
        print("ERROR: Unable to generate availability report.")
        raise SystemExit(1)

    print("\nAvailability Report Generated Successfully")
    print("-" * 45)
    print(f"Report location: {REPORT_FILE}")
    print(f"Total records exported: {len(results)}")

    logging.info("Network monitoring completed")