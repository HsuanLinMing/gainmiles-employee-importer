import argparse
import sys

from employee_importer.importer import run

DEFAULT_FILE = "interview_employee_data.xlsx"
DEFAULT_API_URL = "http://localhost:8000/api/employees"


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Validate employee data from an XLSX file and POST valid rows to the API."
    )
    parser.add_argument("--file", default=DEFAULT_FILE, help="Path to the XLSX file.")
    parser.add_argument("--api-url", default=DEFAULT_API_URL, help="Employees API endpoint.")
    return parser.parse_args(argv)


def print_summary(summary):
    print()
    print("=== Summary ===")
    print(f"Total rows:      {summary['total']}")
    print(f"Valid rows:      {summary['valid']}")
    print(f"Invalid rows:    {len(summary['invalid'])}")
    print(f"Imported rows:   {len(summary['imported'])}")
    print(f"API failed rows: {len(summary['failed'])}")

    if summary["invalid"]:
        print("\nInvalid rows:")
        for item in summary["invalid"]:
            eid = item["employee_id"] or "(missing)"
            errors = "; ".join(item["errors"])
            print(f"  row {item['row']:>3} | {eid:<10} | {errors}")

    if summary["failed"]:
        print("\nAPI failed rows:")
        for item in summary["failed"]:
            status = item["status"] if item["status"] is not None else "connection error"
            print(f"  row {item['row']:>3} | {item['employee_id']:<10} | {status} | {item['detail']}")


def main(argv=None):
    args = parse_args(argv)
    try:
        summary = run(args.file, args.api_url)
    except (FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print_summary(summary)
    return 0


if __name__ == "__main__":
    sys.exit(main())
