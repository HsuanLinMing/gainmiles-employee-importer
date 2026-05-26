# gainmiles-employee-importer

A small Python script for the GainMiles Python Online Test. Reads the monthly HR
employee XLSX, validates each row, then POSTs valid rows to the employees API.

## Requirements

- Python 3.9+
- Packages listed in `requirements.txt`

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python main.py --file interview_employee_data.xlsx
```

Optional `--api-url` (defaults to `http://localhost:8000/api/employees`):

```bash
python main.py --file interview_employee_data.xlsx --api-url http://localhost:8000/api/employees
```

## Test

```bash
pytest
```

## Validation rules

Each row in the `Employee Data` sheet must satisfy:

- `employee_id` — required, unique across the file
- `name` — required, length 1–50 after trimming
- `email` — required, must match a basic email format
- `department` — required, non-empty after trimming
- `salary` — required, positive integer (`> 0`); Excel numeric cells like
  `50000.0` are normalized to `50000`, while decimal amounts are rejected
- `join_date` — required, valid `YYYY-MM-DD` date (also accepts native
  `date` / `datetime` cells produced by Excel)

The `notes` column is read but not sent to the API.

## Import logic

1. Read all data rows from the `Employee Data` sheet, skipping the header.
2. Validate each row. Duplicate `employee_id`s mark the second (and later)
   occurrences as invalid.
3. For each valid row, send one `POST` request to the API with only the six
   employee fields above.
4. `HTTP 201` counts as success. Any other status — or a transport-level error
   like a connection refusal or timeout — is recorded as an API failure and
   the script moves on to the next row. A single failing row never aborts the
   batch. If no API server is running on `localhost:8000`, valid rows will be
   listed under API failures; that is expected.
5. After all rows are processed, the script prints a summary with totals plus
   per-row details for invalid and API-failed rows.

## AI 工具使用說明

本作業有使用 AI 工具協助釐清需求、整理實作方向與檢查測試情境。相關對話紀錄會依題目要求於提交時一併附上。
