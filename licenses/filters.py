import django_filters

from licenses.models import License


class LicensesFilter(django_filters.FilterSet):
    divisionname = django_filters.CharFilter(
        field_name="divisionname", lookup_expr="icontains", help_text="Наименование подразделения"
    )
    licgrantdate_from = django_filters.DateFilter(
        field_name="licgrantdate",
        lookup_expr="gte",
        help_text="Выданы не раньше этой даты, формат 2020-01-01",
    )
    licgrantdate_to = django_filters.DateFilter(
        field_name="licgrantdate",
        lookup_expr="lte",
        help_text="Выданы не позже этой даты, формат 2020-01-01",
    )

    class Meta:
        model = License
        fields = ["inn", "licstatus"]
