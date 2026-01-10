from django.contrib import admin

# Register your models here.

from orders.models import Orders


@admin.register(Orders)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("price", "user", "user")