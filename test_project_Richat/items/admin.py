from django.contrib import admin

# Register your models here.

from items.models import Items

@admin.register(Items)
class ItemsAdmin(admin.ModelAdmin):
    list_display = ("name", "description", "price")