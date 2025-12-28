from abc import ABC, abstractmethod
from typing import Optional, List
from django.db import models


class IOrderService(ABC):
    """Interface for order service operations."""

    @abstractmethod
    def create_order(self, user_id: int, items: List[dict]) -> models.Model:
        """Create a new order with items."""
        pass

    @abstractmethod
    def get_user_orders(self, user_id: int) -> models.QuerySet:
        """Get all orders for a user."""
        pass

    @abstractmethod
    def get_order(self, order_id: int, user_id: int) -> Optional[models.Model]:
        """Get a specific order for a user."""
        pass

    @abstractmethod
    def update_order_status(self, order_id: int, status: str, user_id: int) -> models.Model:
        """Update order status."""
        pass

    @abstractmethod
    def calculate_total(self, items: List[dict]) -> float:
        """Calculate total price for order items."""
        pass
