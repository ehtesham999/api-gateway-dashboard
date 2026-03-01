from django.contrib import admin
from .models import Route


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ("path_prefix", "target_url", "created_at")
    list_filter = ("created_at",)

    search_fields = ("path_prefix", "target_url")
    fields = ("path_prefix", "target_url")

    readonly_fields = ("created_at", "updated_at")
