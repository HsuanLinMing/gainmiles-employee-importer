from .api_client import post_employee
from .excel_reader import read_employee_rows
from .validators import PAYLOAD_FIELDS, validate_row


def run(file_path, api_url):
    rows = read_employee_rows(file_path)

    seen_ids = set()
    valid = []
    invalid = []

    for row_num, raw in rows:
        payload, errors = validate_row(raw, seen_ids)
        if errors:
            invalid.append({
                "row": row_num,
                "employee_id": payload.get("employee_id"),
                "errors": errors,
            })
        else:
            valid.append((row_num, {k: payload[k] for k in PAYLOAD_FIELDS}))

    imported = []
    failed = []
    for row_num, payload in valid:
        ok, status, detail = post_employee(api_url, payload)
        if ok:
            imported.append({"row": row_num, "employee_id": payload["employee_id"]})
        else:
            failed.append({
                "row": row_num,
                "employee_id": payload["employee_id"],
                "status": status,
                "detail": detail,
            })

    return {
        "total": len(rows),
        "valid": len(valid),
        "invalid": invalid,
        "imported": imported,
        "failed": failed,
    }
