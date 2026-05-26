from pathlib import Path

from openpyxl import load_workbook

SHEET_NAME = "Employee Data"
COLUMNS = ["employee_id", "name", "email", "department", "salary", "join_date", "notes"]


def read_employee_rows(file_path, sheet_name=SHEET_NAME):
    path = Path(file_path)
    if not path.is_file():
        raise FileNotFoundError(f"Excel file not found: {file_path}")

    wb = load_workbook(path, data_only=True, read_only=True)
    if sheet_name not in wb.sheetnames:
        raise ValueError(
            f'Sheet "{sheet_name}" not found in {file_path}. '
            f"Available sheets: {wb.sheetnames}"
        )

    ws = wb[sheet_name]
    rows = []
    for row_idx, row in enumerate(ws.iter_rows(values_only=True), start=1):
        if row_idx == 1:
            continue
        if all(cell is None for cell in row):
            continue
        raw = {col: row[i] if i < len(row) else None for i, col in enumerate(COLUMNS)}
        rows.append((row_idx, raw))
    return rows
