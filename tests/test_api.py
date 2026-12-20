import datetime

import pytest
from rest_framework.test import APIClient

from licenses.models import License


def make_license(**kwargs):
    data = {
        "licgrantdate": datetime.date(2020, 1, 1),
        "licexpiration": datetime.date(2025, 1, 1),
        "licenteringdate": datetime.date(2020, 1, 1),
        "orddate": datetime.date(2020, 1, 1),
    }
    return License.objects.create(**(data | kwargs))


@pytest.mark.django_db
def test_filter_by_status():
    make_license(licstatus="Действует")
    make_license(licstatus="Прекращена")

    response = APIClient().get("/api/licenses/", {"licstatus": "Действует"})

    assert response.status_code == 200
    assert response.data["count"] == 1


@pytest.mark.django_db
def test_search_lastname():
    make_license(lastname="ИВАНОВ")
    make_license(lastname="ПЕТРОВ")

    response = APIClient().get("/api/licenses/", {"search": "иванов"})

    assert response.status_code == 200
    assert response.data["count"] == 1


@pytest.mark.django_db
def test_filter_by_licgrantdate():
    make_license(licgrantdate=datetime.date(2020, 1, 1))
    make_license(licgrantdate=datetime.date(2021, 1, 1))
    make_license(licgrantdate=datetime.date(2022, 1, 1))

    response = APIClient().get("/api/licenses/", {"licgrantdate_from": "2021-01-01"})

    assert response.status_code == 200
    assert response.data["count"] == 2

    response = APIClient().get("/api/licenses/", {"licgrantdate_to": "2020-01-01"})

    assert response.status_code == 200
    assert response.data["count"] == 1


@pytest.mark.django_db
def test_unknown_status_returns_400():

    response = APIClient().get("/api/licenses/", {"licstatus": "abc"})

    assert response.status_code == 400


@pytest.mark.django_db
def test_prohibited_request():
    response = APIClient().post("/api/licenses/", {})
    assert response.status_code == 405
