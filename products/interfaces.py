from abc import ABC, abstractmethod
from typing import Optional
from django.db import models


class IProductService(ABC):
    """Interface for product service operations."""

    @abstractmethod
    def create_product(self, name: str, description: str, price: float, stock: int) -> models.Model:
        """Create a new product."""
        pass

    @abstractmethod
    def update_product(self, product_id: int, **kwargs) -> models.Model:
        """Update an existing product."""
        pass

    @abstractmethod
    def delete_product(self, product_id: int) -> bool:
        """Delete a product."""
        pass

    @abstractmethod
    def get_product(self, product_id: int) -> Optional[models.Model]:
        """Get a single product by ID."""
        pass

    @abstractmethod
    def get_all_products(self) -> models.QuerySet:
        """Get all products."""
        pass

    @abstractmethod
    def check_stock(self, product_id: int, quantity: int) -> bool:
        """Check if product has sufficient stock."""
        pass
