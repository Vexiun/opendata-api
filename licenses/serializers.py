from rest_framework import serializers

from licenses.models import License


class LicenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = License
        fields = (
            "id",
            "licnumber",
            "licnumbererul",
            "licstatus",
            "licgrantdate",
            "licexpiration",
            "lictermdate",
            "licenteringdate",
            "lastname",
            "firstname",
            "patronymic",
            "inn",
            "ogrnie",
            "listofservice",
            "divisionname",
            "ordnumber",
            "orddate",
            "verificdate",
            "verificbasis",
            "actsdetails",
            "prescriptioninfo",
        )
