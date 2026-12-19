import django_filters

from licenses.models import License


class LicensesFilter(django_filters.FilterSet):
    divisionname = django_filters.CharFilter(field_name="divisionname", lookup_expr="icontains")
    licgrantdate_from = django_filters.DateFilter(field_name="licgrantdate", lookup_expr="gte")
    licgrantdate_to = django_filters.DateFilter(field_name="licgrantdate", lookup_expr="lte")

    class Meta:
        model = License
        fields = ["inn", "licstatus"]
