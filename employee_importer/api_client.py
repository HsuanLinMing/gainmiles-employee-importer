import requests

SUCCESS_STATUS = 201
DEFAULT_TIMEOUT = 10


def post_employee(url, payload, timeout=DEFAULT_TIMEOUT):
    try:
        response = requests.post(url, json=payload, timeout=timeout)
    except requests.RequestException as exc:
        return False, None, f"{type(exc).__name__}: {exc}"

    if response.status_code == SUCCESS_STATUS:
        return True, response.status_code, None

    try:
        detail = response.json()
    except ValueError:
        detail = response.text
    return False, response.status_code, detail
