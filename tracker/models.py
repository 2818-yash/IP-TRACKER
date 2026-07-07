from django.db import models

class Visitor(models.Model):

    token = models.CharField(
    max_length=255,
    blank=True,
    null=True,
    default=""
)

    ip_address = models.CharField(max_length=100)

    city = models.CharField(max_length=100, blank=True)
    region = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)
    postal = models.CharField(max_length=50, blank=True)

    latitude = models.CharField(max_length=50, blank=True)
    longitude = models.CharField(max_length=50, blank=True)

    timezone = models.CharField(max_length=100, blank=True)

    isp = models.CharField(max_length=255, blank=True)
    organization = models.CharField(max_length=255, blank=True)

    browser = models.CharField(max_length=100, blank=True)
    operating_system = models.CharField(max_length=100, blank=True)
    device = models.CharField(max_length=100, blank=True)

    user_agent = models.TextField(blank=True)

    clicked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.ip_address