from django.db import models
from typing import Optional
from .interfaces import IProductService
from .models import Product


class ProductService(IProductService):
    """Service class for product operations."""

    def create_product(self, name: str, description: str, price: float, stock: int) -> models.Model:
        """Create a new product."""
        if price <= 0:
            raise ValueError("Price must be positive")
        if stock < 0:
            raise ValueError("Stock cannot be negative")

        product = Product.objects.create(
            name=name,
            description=description,
            price=price,
            stock=stock
        )
        return product

    def update_product(self, product_id: int, **kwargs) -> models.Model:
        """Update an existing product."""
        try:
            product = Product.objects.get(id=product_id)

            # Validate price if provided
            if 'price' in kwargs and kwargs['price'] <= 0:
                raise ValueError("Price must be positive")

            # Validate stock if provided
            if 'stock' in kwargs and kwargs['stock'] < 0:
                raise ValueError("Stock cannot be negative")

            # Update fields
            for key, value in kwargs.items():
                if hasattr(product, key):
                    setattr(product, key, value)

            product.save()
            return product
        except Product.DoesNotExist:
            raise ValueError(f"Product with id {product_id} does not exist")

    def delete_product(self, product_id: int) -> bool:
        """Delete a product."""
        try:
            product = Product.objects.get(id=product_id)
            product.delete()
            return True
        except Product.DoesNotExist:
            return False

    def get_product(self, product_id: int) -> Optional[models.Model]:
        """Get a single product by ID."""
        try:
            return Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return None

    def get_all_products(self) -> models.QuerySet:
        """Get all products."""
        return Product.objects.all()

    def check_stock(self, product_id: int, quantity: int) -> bool:
        """Check if product has sufficient stock."""
        try:
            product = Product.objects.get(id=product_id)
            return product.stock >= quantity
        except Product.DoesNotExist:
            return False
