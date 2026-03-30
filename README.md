# XE Currency Converter - Python

A Python conversion of the original `sanjquant/XECurrencyConverter` Playwright project.

This version keeps the same goal:
- read currency conversion scenarios from CSV
- open XE Currency Converter
- enter amount and currencies
- capture the displayed rate
- calculate the expected converted value
- compare expected and actual results

## Tech stack
- Python 3.11+
- Playwright for Python
- pytest
- python-dotenv

## Project structure
```text
xe_currency_converter_python/
├── env/
│   └── .env.local.example
├── pages/
│   └── currency_converter_page.py
├── test_data/
│   └── curr_pair.csv
├── tests/
│   └── test_xe_currency_conversion.py
├── utils/
│   └── number_formatter.py
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup
```bash
python -m venv .venv
```

### Windows
```bash
.venv\Scripts\activate
```

### macOS/Linux
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
playwright install
```

## Environment setup
Copy the example file and update the URL if needed.

### Windows
```bash
copy env\.env.local.example env\.env.local
```

### macOS/Linux
```bash
cp env/.env.local.example env/.env.local
```

Default URL:
```env
URL2=https://www.xe.com/currencyconverter/
```

## Run the tests
```bash
pytest -m smoketest -v
```

Or run everything:
```bash
pytest -v
```

## Notes
- The XE site can change its DOM, labels, or consent dialogs at any time.
- The selectors in this Python repo are based on the behaviour and structure used in the original JavaScript project.
- Small timing or UI differences may require minor selector updates in future.
