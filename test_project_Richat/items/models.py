from django.db import models

# Create your models here.

class Items(models.Model):
    name = models.CharField(max_length = 50, db_column = "name_item", null = False, blank = False, unique = True)
    description = models.TextField(db_column = "description_item", null = True, blank = True, db_default = "No description")
    price = models.IntegerField(null = False, blank = False, db_column = "price_item", default = 0, db_default = 0)

    def __str__(self):
        return f"item {self.name}"

    class Meta:
        db_table = "items"
        get_latest_by = "name"
        ordering = ["name"]
        indexes = [
            models.Index(fields = ["name", "id"], name = "name_id_id_idx")
        ]
        # constraints = None
        verbose_name = "Items"