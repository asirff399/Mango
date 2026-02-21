from django.db import models


class Order(models.Model):
    STATUS_NEW = "new"
    STATUS_DELIVERED = "delivered"
    STATUS_CHOICES = [
        (STATUS_NEW, "New"),
        (STATUS_DELIVERED, "Delivered"),
    ]

    full_name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20, db_index=True)
    email = models.EmailField(blank=True)
    address = models.TextField()
    mango_type = models.CharField(max_length=80)
    quantity = models.PositiveIntegerField()
    district = models.CharField(max_length=60)
    delivery_date = models.DateField()
    special_note = models.TextField(blank=True)
    delivery_charge = models.PositiveIntegerField(default=0)
    unit_price = models.PositiveIntegerField(default=0)
    total_price = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default=STATUS_NEW)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} - {self.mango_type} ({self.quantity}kg)"
