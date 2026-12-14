
# Project 01 - Network Device Availability Monitor

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)
![Tests](https://img.shields.io/badge/Tests-12%20Passed-brightgreen)
![Status](https://img.shields.io/badge/Development-Complete-brightgreen)

## Project Overview

This project demonstrates how Python can automate network device availability monitoring by performing ICMP reachability checks against a predefined device inventory.

The application validates IP addresses, performs network reachability checks, generates timestamped CSV reports, records operational events, and implements exception handling.

The solution simulates a common enterprise IT operations scenario in which administrators need to monitor multiple network devices, identify potential connectivity issues, and generate operational reports without performing repetitive manual checks.

## Business Use Case

Enterprise IT operations teams are responsible for maintaining the availability and reliability of network-connected infrastructure, including:

- Servers
- Workstations
- Network printers
- Routers
- Switches
- Other network-connected devices

Manually checking individual devices can become time-consuming as infrastructure grows.

This project demonstrates how Python automation can help streamline routine monitoring activities, standardize operational reporting, and improve visibility into network device reachability.

## Project Objectives

- Read network device information from a CSV inventory file.
- Validate IPv4 and IPv6 address formats.
- Automate ICMP reachability checks using Python.
- Identify reachable devices and devices that do not respond.
- Generate timestamped availability reports.
- Implement structured application logging.
- Implement exception handling and controlled application termination.
- Perform manual functional testing.
- Develop and execute automated unit tests.
- Document implementation and testing evidence.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Automation programming |
| Windows PowerShell | Command-line execution and testing |
| Visual Studio Code | Development environment |
| Python Virtual Environment | Development environment isolation |
| ICMP / Ping | Network reachability testing |
| CSV | Device inventory and operational reporting |
| Git | Version control |
| GitHub | Project documentation and hosting |

## Python Modules

| Module | Purpose |
|---|---|
| subprocess | Execute system ping commands |
| csv | Read device inventory and generate reports |
| datetime | Generate monitoring timestamps |
| logging | Record monitoring activities and errors |
| pathlib | Manage file and directory paths |
| ipaddress | Validate IPv4 and IPv6 addresses |
| unittest | Perform automated unit testing |
| unittest.mock | Simulate subprocess responses and exceptions |
| tempfile | Create isolated temporary testing environments |

All modules used in this project are included in the Python standard library. No third-party Python packages are required.

## Technical Skills Demonstrated

- Python scripting and IT automation
- Network infrastructure monitoring
- IP address validation
- ICMP reachability testing
- CSV data processing
- File and directory management
- Application logging
- Exception handling
- Automated unit testing
- Mock-based testing
- Operational troubleshooting
- Git version control
- Technical documentation

## Project Structure

```text
project-01-network-device-monitor/
├── README.md
├── network_monitor.py
├── data/
│   └── devices.csv
├── logs/
│   └── monitor.log
├── reports/
│   └── availability_report.csv
├── screenshots/
│   ├── 01-application-execution.png
│   ├── 02-availability-report.png
│   ├── 03-application-logging.png
│   ├── 04-missing-inventory-error.png
│   ├── 05-report-permission-error.png
│   └── 06-unit-test-results.png
└── tests/
    └── test_network_monitor.py
```

The `logs/` and `reports/` directories contain locally generated application output and are excluded from version control through `.gitignore`.

These directories are created automatically as needed during application execution.

## Application Architecture and Workflow

```mermaid
flowchart TD
    A[Start Network Monitor] --> B[Initialize Application Logging]
    B --> C[Load CSV Device Inventory]
    C --> D{Inventory Loaded Successfully?}
    D -->|No| E[Log Error and Exit with Code 1]
    D -->|Yes| F[Process Next Device]
    F --> G{Valid IP Address?}
    G -->|Yes| H[Execute ICMP Ping]
    G -->|No| I[Record Invalid IP Address]
    H --> J[Evaluate Reachability Status]
    J --> K[Record Timestamp and Monitoring Result]
    I --> K
    K --> L[Log Device Monitoring Result]
    L --> M{More Devices?}
    M -->|Yes| F
    M -->|No| N[Generate CSV Availability Report]
    N --> O{Report Generated Successfully?}
    O -->|No| E
    O -->|Yes| P[Log Monitoring Completion]
    P --> Q[Exit with Code 0]
```

## Application Features

### Device Inventory Management

The application reads network device information from a predefined CSV inventory file using Python's `csv.DictReader`.

Each inventory record contains:

- Device name
- IP address
- Device type

### IP Address Validation

The application uses Python's `ipaddress` module to validate IPv4 and IPv6 address formats before attempting network reachability checks.

Invalid IP addresses are identified and excluded from ping execution.

### Network Reachability Monitoring

The application uses Python's `subprocess` module to execute Windows ping commands.

The following monitoring statuses are supported:

| Status | Description |
|---|---|
| Reachable | A successful ICMP response was detected |
| Unreachable | A successful ICMP response was not detected |
| Invalid IP Address | The supplied IP address failed validation |
| Timeout | The ping subprocess exceeded its execution timeout |
| Error | An operating system error prevented ping execution |

### Availability Reporting

Monitoring results are exported to a timestamped CSV availability report.

The report contains the following fields:

| Field | Description |
|---|---|
| timestamp | Date and time of the monitoring check |
| device_name | Network device name |
| ip_address | Device IP address |
| device_type | Device classification |
| ip_validation | IP address validation result |
| availability_status | Network reachability result |

The generated report is stored locally at:

```text
reports/availability_report.csv
```

The report is overwritten during each successful monitoring execution.

### Application Logging

The application uses Python's logging module to record operational events.

The generated log file is stored locally at:

```text
logs/monitor.log
```

The application implements three logging severity levels:

| Log Level | Purpose |
|---|---|
| INFO | Normal application activities and successful operations |
| WARNING | Invalid IP addresses, unreachable devices, and timeouts |
| ERROR | Ping execution errors and critical file operation failures |

Logging provides visibility into application execution and supports operational troubleshooting.

### Exception Handling

The application implements exception handling for the following scenarios:

- Missing device inventory file
- Device inventory file access errors
- Invalid IP addresses
- Ping subprocess timeouts
- Ping command execution errors
- Availability report generation errors
- Report file permission errors

Critical inventory and report generation failures result in controlled application termination.

### Application Exit Codes

| Exit Code | Description |
|---|---|
| 0 | Application execution completed successfully |
| 1 | A handled critical application error occurred |

An exit code of `0` indicates successful application execution and report generation. It does not indicate that every monitored device is reachable.

## Installation and Execution

### Prerequisites

- Windows operating system
- Python 3.14
- Git
- Windows PowerShell

Visual Studio Code is recommended for development and code review.

### Step 1 - Clone the Repository

```powershell
git clone https://github.com/imendez1/python-it-automation-portfolio.git
```

### Step 2 - Navigate to the Repository

```powershell
cd python-it-automation-portfolio
```

### Step 3 - Create a Python Virtual Environment

```powershell
python -m venv .venv
```

### Step 4 - Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

No additional Python packages are required.

### Step 5 - Navigate to Project 01

```powershell
cd project-01-network-device-monitor
```

### Step 6 - Execute the Application

```powershell
python network_monitor.py
```

### Step 7 - Verify the Application Exit Code

```powershell
$LASTEXITCODE
```

### Step 8 - View the Availability Report

```powershell
Import-Csv .\reports\availability_report.csv | Format-Table -AutoSize
```

### Step 9 - View Application Logs

```powershell
Get-Content .\logs\monitor.log -Tail 8
```

## Sample Device Inventory

The project uses non-sensitive sample data for controlled testing.

```csv
device_name,ip_address,device_type
Localhost,127.0.0.1,Workstation
Loopback-Test,127.0.0.2,Test Device
Invalid-IP-Test,999.999.999.999,Test Device
```

The invalid IP address is intentionally included to demonstrate input validation and error handling.

## Sample Monitoring Results

| Device Name | IP Address | IP Validation | Availability Status |
|---|---|---|---|
| Localhost | 127.0.0.1 | Valid | Reachable |
| Loopback-Test | 127.0.0.2 | Valid | Reachable |
| Invalid-IP-Test | 999.999.999.999 | Invalid | Invalid IP Address |

### Monitoring Summary

| Metric | Result |
|---|---:|
| Inventory records processed | 3 |
| Valid IP addresses | 2 |
| Invalid IP addresses | 1 |
| Reachable addresses | 2 |
| Report records exported | 3 |
| Application exit code | 0 |

Both reachable addresses are IPv4 loopback addresses used for controlled local testing.

## Testing and Validation

The application was validated through manual functional testing and automated unit testing.

### Manual Functional Testing

| Test Scenario | Expected Result | Status |
|---|---|---|
| Device inventory loading | Load all three inventory records | PASS |
| Valid IPv4 address | Successful validation | PASS |
| Invalid IP address | Reject invalid address | PASS |
| Local ICMP reachability | Detect successful loopback response | PASS |
| CSV report generation | Export monitoring results | PASS |
| Application logging | Record monitoring events | PASS |
| Missing inventory file | Display error and exit with code 1 | PASS |
| Read-only report file | Display permission error and exit with code 1 | PASS |
| Inventory file restoration | Restore normal application execution | PASS |
| Report permission restoration | Restore normal report generation | PASS |
| Git ignore verification | Exclude generated reports and logs | PASS |
| Python syntax verification | Compile without syntax errors | PASS |

### Automated Unit Testing

The project uses Python's built-in `unittest` framework.

Mock-based testing is implemented using `unittest.mock` to simulate network responses and subprocess exceptions without requiring external network connectivity.

Temporary directories are used to isolate file-based tests from the actual project inventory and reports.

| Test Category | Number of Tests | Passed |
|---|---:|---:|
| Device inventory loading | 1 | 1 |
| IP address validation | 5 | 5 |
| Network reachability and exception handling | 5 | 5 |
| CSV report generation | 1 | 1 |
| **Total** | **12** | **12** |

### Automated Test Cases

| Test Case | Result |
|---|---|
| test_load_devices | PASS |
| test_validate_ip_valid_ipv4 | PASS |
| test_validate_ip_valid_ipv6 | PASS |
| test_validate_ip_invalid | PASS |
| test_validate_ip_empty | PASS |
| test_validate_ip_text | PASS |
| test_ping_device_reachable | PASS |
| test_ping_device_unreachable | PASS |
| test_ping_device_invalid_ip | PASS |
| test_ping_device_timeout | PASS |
| test_ping_device_error | PASS |
| test_generate_report | PASS |

### Execute the Automated Test Suite

From the Project 01 directory, execute:

```powershell
python -m unittest discover -s tests -v
```

### Final Testing Results

| Metric | Result |
|---|---|
| Total automated tests | 12 |
| Tests passed | 12 |
| Tests failed | 0 |
| Test errors | 0 |
| Test pass rate | 100% |
| Recorded execution time | 0.009 seconds |
| Test suite exit code | 0 |

The 100% pass rate represents the implemented automated test cases and does not indicate 100% source code coverage.

## Screenshot Evidence

### 1. Successful Application Execution

Demonstrates device inventory loading, IP address validation, network reachability monitoring, CSV report generation, and successful application termination.

![Successful Application Execution](screenshots/01-application-execution.png)

### 2. Availability Report

Demonstrates successful CSV report generation and structured monitoring results displayed through Windows PowerShell.

![Availability Report](screenshots/02-availability-report.png)

### 3. Application Logging

Demonstrates timestamped operational logging, informational events, warning messages, and successful monitoring completion.

![Application Logging](screenshots/03-application-logging.png)

### 4. Missing Inventory Error Handling

Demonstrates controlled application termination when the required device inventory file is unavailable.

The application records the error and returns exit code `1`.

![Missing Inventory Error Handling](screenshots/04-missing-inventory-error.png)

### 5. Report Permission Error Handling

Demonstrates exception handling when the application attempts to write to a read-only availability report.

The application records the permission error and returns exit code `1`.

![Report Permission Error Handling](screenshots/05-report-permission-error.png)

### 6. Automated Unit Testing Results

Demonstrates successful execution of all 12 automated unit tests with no failures or errors.

![Automated Unit Testing Results](screenshots/06-unit-test-results.png)

## Security Considerations

- The project uses authorized lab environments and non-sensitive sample data.
- No production network infrastructure or customer information is included.
- No credentials, passwords, API keys, or authentication tokens are required.
- IP addresses are validated before ping command execution.
- System commands are executed using argument lists rather than shell command strings.
- Generated reports and logs are excluded from version control.
- Python virtual environment files and cache files are excluded from version control.
- Personal Windows username information has been redacted from published testing screenshots.

## Project Limitations

- The current ping implementation is designed for Windows.
- Live reachability testing was performed using IPv4 loopback addresses.
- IPv6 address validation is supported and tested, but IPv6 reachability monitoring has not been verified.
- An unsuccessful ICMP reachability check does not necessarily indicate that a device is offline.
- Firewalls, network policies, and device configurations may prevent ICMP responses.
- Devices are monitored sequentially rather than concurrently.
- The application performs a single monitoring cycle per execution.
- The CSV availability report is overwritten during each successful execution.
- The application does not currently implement alert notifications or historical availability calculations.
- The project is a controlled proof of concept rather than a production-ready enterprise monitoring platform.

## Project Outcomes

The completed project demonstrates:

- Automated network device reachability checks.
- Structured device inventory processing.
- Input validation before network command execution.
- Timestamped operational reporting.
- Application logging and troubleshooting support.
- Controlled handling of critical file operation failures.
- Successful application recovery following simulated failure scenarios.
- Automated testing of core application functions.
- Practical application of Python to IT operations workflows.

## Lessons Learned

Throughout the development of this project, the following concepts were reinforced:

- Organizing Python automation projects using structured directories.
- Using relative project paths to improve portability.
- Processing structured CSV data with Python.
- Validating input before executing system commands.
- Automating Windows network troubleshooting commands.
- Implementing application logging for operational visibility.
- Handling exceptions to prevent uncontrolled application failures.
- Using application exit codes to communicate execution results.
- Testing failure scenarios through controlled fault simulation.
- Using mock objects to test network-related functions.
- Using temporary directories to isolate file-based tests.
- Protecting sensitive operational data through Git ignore rules.
- Documenting technical implementation and testing evidence.

## Future Enhancements

Potential future improvements include:

- Cross-platform Windows and Linux support.
- Verified IPv6 reachability monitoring.
- Concurrent device monitoring using multithreading.
- Configurable ping attempts and timeout values.
- Scheduled and recurring monitoring execution.
- Historical availability reporting.
- Device uptime and availability calculations.
- Email or Microsoft Teams alert notifications.
- TCP port and service availability monitoring.
- SNMP-based device monitoring.
- Integration with AWS CloudWatch.
- Continuous integration using GitHub Actions.
- Expanded automated test coverage.

## Project Status

| Milestone | Status |
|---|---|
| Project Planning | Complete |
| Development Environment | Complete |
| Project Directory Structure | Complete |
| Core Python Development | Complete |
| Reporting and Logging | Complete |
| Exception Handling | Complete |
| Manual Functional Testing | Complete |
| Automated Unit Testing | Complete |
| Screenshot Documentation | Complete |
| Technical Documentation | Complete |

- **Project Started:** December 13, 2026
- **Development Completed:** December 14, 2026
- **Development Status:** Complete
- **Automated Tests:** 12/12 Passed
- **Test Pass Rate:** 100%

## Author

**Isaac Mendez**

IT Operations | Cloud Engineering | Python Automation

GitHub: [imendez1](https://github.com/imendez1)

---

This project is part of my Python IT Automation Portfolio, demonstrating practical automation solutions for IT operations, network infrastructure, system administration, and cloud engineering.