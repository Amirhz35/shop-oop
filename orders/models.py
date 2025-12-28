from django.db import models
from django.contrib.auth.models import User
from django.conf import settings


class Order(models.Model):
    """Order model for the shop."""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='orders'
    )
    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Total order price"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Order"
        verbose_name_plural = "Orders"

    def __str__(self):
        return f"Order {self.id} by {self.user.username} - {self.status}"

    def can_be_cancelled(self):
        """Check if order can be cancelled."""
        return self.status == 'pending'

    def can_be_completed(self):
        """Check if order can be completed."""
        return self.status == 'pending'


class OrderItem(models.Model):
    """Order item model linking orders to products."""
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items'
    )
    product = models.ForeignKey(
        'products.Product',
        on_delete=models.CASCADE
    )
    quantity = models.PositiveIntegerField()
    price_at_purchase = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Price of product at time of purchase"
    )

    class Meta:
        verbose_name = "Order Item"
        verbose_name_plural = "Order Items"

    def __str__(self):
        return f"{self.quantity}x {self.product.name} in Order {self.order.id}"

    def get_total_price(self):
        """Calculate total price for this item."""
        return self.quantity * self.price_at_purchase
