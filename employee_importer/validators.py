import re
from datetime import date, datetime

EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
NAME_MIN_LEN = 1
NAME_MAX_LEN = 50
DATE_FORMAT = "%Y-%m-%d"

PAYLOAD_FIELDS = ("employee_id", "name", "email", "department", "salary", "join_date")


def _is_blank(value):
    if value is None:
        return True
    if isinstance(value, str) and value.strip() == "":
        return True
    return False


def validate_employee_id(raw, seen_ids):
    if _is_blank(raw):
        return None, "employee_id is required"
    value = str(raw).strip()
    if value in seen_ids:
        return value, f"duplicate employee_id: {value}"
    return value, None


def validate_name(raw):
    if _is_blank(raw):
        return None, "name is required"
    value = str(raw).strip()
    if not (NAME_MIN_LEN <= len(value) <= NAME_MAX_LEN):
        return value, f"name length must be between {NAME_MIN_LEN} and {NAME_MAX_LEN}"
    return value, None


def validate_email(raw):
    if _is_blank(raw):
        return None, "email is required"
    value = str(raw).strip()
    if not EMAIL_RE.match(value):
        return value, "email format invalid"
    return value, None


def validate_department(raw):
    if _is_blank(raw):
        return None, "department is required"
    return str(raw).strip(), None


def validate_salary(raw):
    if raw is None or raw == "":
        return None, "salary is required"
    if isinstance(raw, float) and raw.is_integer():
        raw = int(raw)
    if isinstance(raw, bool) or not isinstance(raw, int):
        return raw, "salary must be a positive integer"
    if raw <= 0:
        return raw, "salary must be greater than 0"
    return raw, None


def validate_join_date(raw):
    if _is_blank(raw):
        return None, "join_date is required"
    if isinstance(raw, datetime):
        return raw.date().strftime(DATE_FORMAT), None
    if isinstance(raw, date):
        return raw.strftime(DATE_FORMAT), None
    if isinstance(raw, str):
        value = raw.strip()
        try:
            parsed = datetime.strptime(value, DATE_FORMAT).date()
        except ValueError:
            return value, "join_date must be a valid date in YYYY-MM-DD format"
        return parsed.strftime(DATE_FORMAT), None
    return raw, "join_date must be a valid date in YYYY-MM-DD format"


def validate_row(raw, seen_ids):
    errors = []
    employee_id, err = validate_employee_id(raw.get("employee_id"), seen_ids)
    if err:
        errors.append(err)
    elif employee_id is not None:
        seen_ids.add(employee_id)

    name, err = validate_name(raw.get("name"))
    if err:
        errors.append(err)

    email, err = validate_email(raw.get("email"))
    if err:
        errors.append(err)

    department, err = validate_department(raw.get("department"))
    if err:
        errors.append(err)

    salary, err = validate_salary(raw.get("salary"))
    if err:
        errors.append(err)

    join_date, err = validate_join_date(raw.get("join_date"))
    if err:
        errors.append(err)

    payload = {
        "employee_id": employee_id,
        "name": name,
        "email": email,
        "department": department,
        "salary": salary,
        "join_date": join_date,
    }
    return payload, errors
