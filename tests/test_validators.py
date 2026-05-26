from datetime import date, datetime

from employee_importer.validators import validate_row


def _row(**overrides):
    base = {
        "employee_id": "E001",
        "name": "John Chan",
        "email": "john.chan@company.com",
        "department": "IT",
        "salary": 50000,
        "join_date": "2022-03-15",
    }
    base.update(overrides)
    return base


def test_valid_row_passes():
    payload, errors = validate_row(_row(), set())
    assert errors == []
    assert payload == {
        "employee_id": "E001",
        "name": "John Chan",
        "email": "john.chan@company.com",
        "department": "IT",
        "salary": 50000,
        "join_date": "2022-03-15",
    }


def test_employee_id_empty_fails():
    _, errors = validate_row(_row(employee_id=None), set())
    assert any("employee_id" in e for e in errors)

    _, errors = validate_row(_row(employee_id="   "), set())
    assert any("employee_id" in e for e in errors)


def test_employee_id_duplicate_fails():
    seen = set()
    _, errors_first = validate_row(_row(employee_id="E001"), seen)
    _, errors_second = validate_row(_row(employee_id="E001"), seen)
    assert errors_first == []
    assert any("duplicate" in e for e in errors_second)


def test_name_empty_fails():
    _, errors = validate_row(_row(name=""), set())
    assert any("name" in e for e in errors)


def test_name_too_long_fails():
    _, errors = validate_row(_row(name="x" * 51), set())
    assert any("name" in e for e in errors)


def test_name_is_trimmed():
    payload, errors = validate_row(_row(name="  Bob Leung"), set())
    assert errors == []
    assert payload["name"] == "Bob Leung"


def test_invalid_email_fails():
    for bad in ["tom.yeung-at-company", "chloe .mak@company.com", "no-at-sign", "a@b"]:
        _, errors = validate_row(_row(email=bad), set())
        assert any("email" in e for e in errors), f"expected email error for {bad!r}"


def test_department_empty_fails():
    _, errors = validate_row(_row(department=""), set())
    assert any("department" in e for e in errors)

    _, errors = validate_row(_row(department=None), set())
    assert any("department" in e for e in errors)


def test_salary_zero_fails():
    _, errors = validate_row(_row(salary=0), set())
    assert any("salary" in e for e in errors)


def test_salary_negative_fails():
    _, errors = validate_row(_row(salary=-3000), set())
    assert any("salary" in e for e in errors)


def test_salary_non_integer_fails():
    for bad in ["N/A", "55000.50", 55000.5, None]:
        _, errors = validate_row(_row(salary=bad), set())
        assert any("salary" in e for e in errors), f"expected salary error for {bad!r}"


def test_salary_integer_float_is_normalized():
    payload, errors = validate_row(_row(salary=55000.0), set())
    assert errors == []
    assert payload["salary"] == 55000


def test_join_date_format_invalid_fails():
    _, errors = validate_row(_row(join_date="20-13-2022"), set())
    assert any("join_date" in e for e in errors)


def test_join_date_invalid_calendar_date_fails():
    _, errors = validate_row(_row(join_date="2022-02-30"), set())
    assert any("join_date" in e for e in errors)


def test_join_date_accepts_date_object():
    payload, errors = validate_row(_row(join_date=date(2022, 3, 15)), set())
    assert errors == []
    assert payload["join_date"] == "2022-03-15"


def test_join_date_accepts_datetime_object():
    payload, errors = validate_row(_row(join_date=datetime(2022, 3, 15, 9, 30)), set())
    assert errors == []
    assert payload["join_date"] == "2022-03-15"
