from django.contrib import admin

# Register your models here.

from discount_and_tax.models import Discounts, Tax

@admin.register(Discounts)
class DiscountsAdmin(admin.ModelAdmin):
    list_display = ('percent', 'order')


@admin.register(Tax)
class TaxAdmin(admin.ModelAdmin):
    list_display = ('percent', 'order')