# Leap Year Checker

A simple Python utility to determine whether a given year is a leap year.

## Description

This project provides a function to check if a year is a leap year based on the Gregorian calendar rules:
- A year is a leap year if it is divisible by 4 AND not divisible by 100, **OR**
- A year is a leap year if it is divisible by 400

## Usage

### Running the Script

```bash
python leap_year.py
```

This will run the example in the `main()` function and check if 2024 is a leap year.

### Using the Function

```python
from leap_year import is_leap_year

is_leap_year(2024)  # Returns True
is_leap_year(1900)  # Returns False
is_leap_year(2000)  # Returns True
```

## Running Tests

Execute the test suite using pytest:

```bash
pytest -v
```

The test suite covers all leap year scenarios:
- Years divisible by 400
- Years divisible by 4 but not 100
- Years divisible by 100 but not 400
- Years not divisible by 4

## Project Structure

```
leapyear/
├── leap_year.py          # Main module with is_leap_year() function
├── tests/
│   └── test_leap_year.py # Test suite
├── pytest.ini            # Pytest configuration
└── README.MD             # This file
```

## Requirements

- Python 3.x
- pytest (for running tests)

## Example Output

```
2024 is a leap year
```
