# OBD Log Analyzer

A small dependency-free Python prototype inspired by a personal vehicle diagnostics project. It summarizes recorded CSV telemetry, including engine RPM, coolant temperature, throttle position and battery voltage, to support exploratory troubleshooting.

## Usage

```sh
python analyze.py sample.csv
python -m unittest -v
```

Supply a CSV with headers and numeric signal columns. Timestamp columns, missing values and nonnumeric entries are ignored. The included data is synthetic.

This tool reads offline logs only. It does not communicate with a vehicle, diagnose faults, alter controls, or certify a vehicle as safe. Developed as an AI-assisted portfolio starter.
