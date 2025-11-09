from django.db import models

class Inventory(models.Model):
    product_id = models.CharField(max_length=64, primary_key=True)
    available = models.IntegerField(default=0)
    reserved = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.product_id} - available: {self.available}"