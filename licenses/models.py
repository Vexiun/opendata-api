from django.db import models


class License(models.Model):
    class LicStatus(models.TextChoices):
        ANNULLED = "Аннулирована"
        TERMINATED = "Прекращена"
        EFFECTIVE = "Действует"
        SUSPENDED = "Приостановлена"

    licnumber = models.CharField()
    licnumbererul = models.CharField()
    licstatus = models.CharField(max_length=15, choices=LicStatus)
    licgrantdate = models.DateField()
    licexpiration = models.DateField()
    lictermdate = models.DateField(null=True, blank=True)
    licenteringdate = models.DateField()
    lastname = models.CharField()
    firstname = models.CharField()
    patronymic = models.CharField()
    inn = models.CharField(max_length=20)
    ogrnie = models.CharField(max_length=20)
    listofservice = models.TextField()
    divisionname = models.CharField()
    ordnumber = models.CharField()
    orddate = models.DateField()
    verificdate = models.DateField(null=True, blank=True)
    verificbasis = models.TextField()
    actsdetails = models.TextField()
    prescriptioninfo = models.TextField()

    class Meta:
        db_table = "licenses"
        ordering = ["licgrantdate", "id"]
        indexes = [
            models.Index(fields=["inn"]),
            models.Index(fields=["ogrnie"]),
            models.Index(fields=["licnumber"]),
            models.Index(fields=["licnumbererul"]),
        ]
