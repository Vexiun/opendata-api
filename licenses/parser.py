from datetime import date, datetime

from licenses.models import License


def convert_to_date(date_str: str) -> date | None:
    date_str = date_str.strip()
    if not date_str:
        return None
    return datetime.strptime(date_str, "%d.%m.%Y").date()


def validate_str(value: str) -> str:
    value = value.strip()
    if value == "Нет данных" or value == "-":
        return ""
    return value


def parse(reader) -> list[License]:
    TEXT_FIELDS = (
        "licnumber",
        "licnumbererul",
        "licstatus",
        "lastname",
        "firstname",
        "patronymic",
        "inn",
        "ogrnie",
        "listofservice",
        "divisionname",
        "ordnumber",
        "verificbasis",
        "actsdetails",
        "prescriptioninfo",
    )

    DATE_FIELDS = (
        "licgrantdate",
        "licexpiration",
        "lictermdate",
        "licenteringdate",
        "orddate",
        "verificdate",
    )

    rows = []
    for row in reader:
        clean_text = {field: validate_str(row[field]) for field in TEXT_FIELDS}
        clean_date = {field: convert_to_date(row[field]) for field in DATE_FIELDS}
        license_obj = License(**(clean_text | clean_date))
        rows.append(license_obj)
    return rows
