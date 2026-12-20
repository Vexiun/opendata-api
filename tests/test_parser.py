import datetime

import pytest

from licenses.parser import convert_to_date, validate_str


def test_valid_convert_to_date():
    assert convert_to_date("13.09.2013") == datetime.date(2013, 9, 13)


def test_empty_convert_to_date():
    assert convert_to_date("") is None


def test_invalid_style_convert_to_date():
    with pytest.raises(ValueError):
        convert_to_date("2013-09-13")


def test_change_null_data_validate_str():
    assert validate_str("Нет данных") == ""


def test_strip_validate_str():
    assert validate_str("   ПРОБЕЛЫ    ") == "ПРОБЕЛЫ"
