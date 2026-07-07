from django.contrib import admin
from .models import Visitor


@admin.register(Visitor)
class VisitorAdmin(admin.ModelAdmin):

    list_display = (
        "token",
        "ip_address",
        "city",
        "region",
        "country",
        "postal",
        "latitude",
        "longitude",
        "timezone",
        "isp",
        "organization",
        "browser",
        "operating_system",
        "device",
        "clicked_at",
    )

    search_fields = (
        "ip_address",
        "city",
        "country",
        "organization",
        "isp",
    )

    readonly_fields = [field.name for field in Visitor._meta.fields]