from django.db import models
from items.models import Items

from django.contrib.auth.models import User

# Create your models here.

class Orders(models.Model):
    items = models.ManyToManyField(Items, db_column = "items_id")

    price = models.IntegerField(null = False, blank = True, db_column = "price_order", db_default = 0, default = 0)

    user = models.ForeignKey(User, on_delete = models.CASCADE, db_column = "user_id", null = True)

    def save(self, *args, **kwargs):
        if not self._state.adding:
            all_price = 0
            for i in self.items.all():
                all_price += i.price
            self.price = all_price
        return super().save(*args, **kwargs)
    
    def __str__(self):
        return f"ored id {self.pk}"
    
    class Meta:
        db_table = "Orders"
        get_latest_by = "items"
        ordering = ["price"]
        indexes = [
            models.Index(fields = ["id"], name = "id_idx")
        ]
        # constraints = None
        verbose_name = "Discount"