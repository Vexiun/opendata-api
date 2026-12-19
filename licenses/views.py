from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from rest_framework.viewsets import ReadOnlyModelViewSet

from licenses.filters import LicensesFilter
from licenses.models import License
from licenses.serializers import LicenseSerializer


class LicensesViewSet(ReadOnlyModelViewSet):
    queryset = License.objects.all()
    serializer_class = LicenseSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = [
        "inn",
        "licnumber",
        "licnumbererul",
        "ogrnie",
        "ordnumber",
        "lastname",
        "firstname",
        "patronymic",
    ]
    filterset_class = LicensesFilter
