from django.db import models


class Product(models.Model):
    """Product model for the shop."""
    name = models.CharField(max_length=200, help_text="Product name")
    description = models.TextField(blank=True, help_text="Product description")
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        help_text="Product price in dollars"
    )
    stock = models.PositiveIntegerField(default=0, help_text="Available stock quantity")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Product"
        verbose_name_plural = "Products"

    def __str__(self):
        return f"{self.name} (${self.price})"

    def is_in_stock(self):
        """Check if product is in stock."""
        return self.stock > 0

    def can_order_quantity(self, quantity):
        """Check if requested quantity can be ordered."""
        return self.stock >= quantity
