from django.db import models

# Create your models here.

class Invoice(models.Model):
    customer_id = models.IntegerField()
    customer_name = models.CharField(max_length=100)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    date = models.DateField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)

    def __str__(self):
        return f"Invoice {self.customer_id} - {self.customer_name}"