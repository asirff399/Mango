from django.contrib import admin
from .models import Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("created_at", "full_name", "phone", "mango_type", "quantity", "district", "total_price", "status")
    list_filter = ("status", "district", "created_at")
    search_fields = ("full_name", "phone", "email")
