import pytest
from django.core.management import call_command

from licenses.models import License


@pytest.mark.django_db
def test_load_data_twice_has_no_duplicates():
    call_command("load_data")
    call_command("load_data")

    assert License.objects.count() == 2295
