from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import LicensesViewSet

routers = DefaultRouter()
routers.register("licenses", LicensesViewSet)


app_name = "licenses"
urlpatterns = [
    path("api/", include(routers.urls)),
]
