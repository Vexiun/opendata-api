from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema, extend_schema_view
from rest_framework.filters import SearchFilter
from rest_framework.viewsets import ReadOnlyModelViewSet

from licenses.filters import LicensesFilter
from licenses.models import License
from licenses.serializers import LicenseSerializer


@extend_schema_view(
    list=extend_schema(
        summary="Список лицензий детективной деятельности",
        description=(
            "Поиск (search): ИНН, ОГРНИП, номер лицензии, номер в ЕРУЛ, номер приказа, ФИО. "
            "Фильтры: статус, ИНН, подразделение, дата выдачи."
        ),
    ),
    retrieve=extend_schema(summary="Одна лицензия"),
)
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
