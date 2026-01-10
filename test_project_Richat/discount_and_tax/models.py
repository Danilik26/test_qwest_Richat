from django.db import models

from orders.models import Orders

from discount_and_tax.errors import *
# Create your models here.

class Discounts(models.Model):
    percent = models.IntegerField(null = False, blank = False, db_column = "percent", db_default = 0, default = 0)

    order = models.OneToOneField(Orders, on_delete = models.CASCADE, db_column = "order_id")

    def save(self, *args, **kwargs):
        if self.percent > 100:
            raise DiscountErrorMore100()
        elif self.percent < 0:
            raise DiscountErrorLess0()
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return f"discount id {self.pk}, order id {self.order.pk}"

    class Meta:
        db_table = "discount"
        get_latest_by = "order"
        ordering = ["percent"]
        indexes = [
            models.Index(fields = ["order", "id"], name = "orders_order_id_id_idx")
        ]
        # constraints = None
        verbose_name = "Discount"


class Tax(models.Model):
    percent = models.IntegerField(null = False, blank = False, db_column = "percent", db_default = 0, default = 0)

    order = models.OneToOneField(Orders, on_delete = models.CASCADE, db_column = "order_id")

    def save(self, *args, **kwargs):
        if self.percent > 100:
            raise TaxErrorMore100()
        elif self.percent < 0:
            raise TaxErrorLes0()
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return f"tax id {self.pk}, order id {self.order.pk}"

    class Meta:
        db_table = "tax"
        get_latest_by = "order"
        ordering = ["percent"]
        indexes = [
            models.Index(fields = ["order", "id"], name = "tax_order_id_id_idx")
        ]
        # constraints = None
        verbose_name = "Tax"