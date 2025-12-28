from django.db import models, transaction
from django.contrib.auth.models import User
from typing import Optional, List
from .interfaces import IOrderService
from .models import Order, OrderItem
from products.models import Product


class OrderService(IOrderService):
    """Service class for order operations."""

    @transaction.atomic
    def create_order(self, user_id: int, items: List[dict]) -> models.Model:
        """Create a new order with items."""
        if not items:
            raise ValueError("Order must contain at least one item")

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            raise ValueError(f"User with id {user_id} does not exist")

        # Calculate total and validate items
        total_price = 0
        order_items_data = []

        for item in items:
            try:
                product = Product.objects.select_for_update().get(id=item['product_id'])
            except Product.DoesNotExist:
                raise ValueError(f"Product with id {item['product_id']} does not exist")

            quantity = item['quantity']
            if quantity <= 0:
                raise ValueError("Quantity must be positive")

            if product.stock < quantity:
                raise ValueError(f"Insufficient stock for product {product.name}")

            price_at_purchase = product.price
            total_price += price_at_purchase * quantity

            order_items_data.append({
                'product': product,
                'quantity': quantity,
                'price_at_purchase': price_at_purchase
            })

            # Reduce stock
            product.stock -= quantity
            product.save()

        # Create order
        order = Order.objects.create(
            user=user,
            total_price=total_price,
            status='pending'
        )

        # Create order items
        for item_data in order_items_data:
            OrderItem.objects.create(
                order=order,
                product=item_data['product'],
                quantity=item_data['quantity'],
                price_at_purchase=item_data['price_at_purchase']
            )

        return order

    def get_user_orders(self, user_id: int) -> models.QuerySet:
        """Get all orders for a user."""
        return Order.objects.filter(user_id=user_id).order_by('-created_at')

    def get_order(self, order_id: int, user_id: int) -> Optional[models.Model]:
        """Get a specific order for a user."""
        try:
            return Order.objects.get(id=order_id, user_id=user_id)
        except Order.DoesNotExist:
            return None

    def update_order_status(self, order_id: int, status: str, user_id: int) -> models.Model:
        """Update order status."""
        valid_statuses = ['pending', 'completed', 'cancelled']
        if status not in valid_statuses:
            raise ValueError(f"Invalid status. Must be one of: {', '.join(valid_statuses)}")

        try:
            order = Order.objects.get(id=order_id, user_id=user_id)
            order.status = status
            order.save()
            return order
        except Order.DoesNotExist:
            raise ValueError(f"Order with id {order_id} does not exist for this user")

    def calculate_total(self, items: List[dict]) -> float:
        """Calculate total price for order items."""
        total = 0
        for item in items:
            try:
                product = Product.objects.get(id=item['product_id'])
                quantity = item['quantity']
                total += product.price * quantity
            except (Product.DoesNotExist, KeyError):
                raise ValueError("Invalid product or quantity in items")
        return total
