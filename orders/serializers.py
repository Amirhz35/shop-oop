from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Order, OrderItem
from .services import OrderService
from products.models import Product


class OrderItemSerializer(serializers.ModelSerializer):
    """Serializer for OrderItem model."""
    product_name = serializers.CharField(source='product.name', read_only=True)
    product_price = serializers.DecimalField(
        source='product.price',
        max_digits=10,
        decimal_places=2,
        read_only=True
    )

    class Meta:
        model = OrderItem
        fields = [
            'id', 'product', 'product_name', 'product_price',
            'quantity', 'price_at_purchase'
        ]
        read_only_fields = ['id', 'price_at_purchase']


class OrderItemCreateSerializer(serializers.Serializer):
    """Serializer for creating order items."""
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

    def validate_product_id(self, value):
        """Validate product exists and is in stock."""
        try:
            product = Product.objects.get(id=value)
            if not product.is_in_stock():
                raise serializers.ValidationError("Product is out of stock.")
        except Product.DoesNotExist:
            raise serializers.ValidationError("Product does not exist.")
        return value


class OrderSerializer(serializers.ModelSerializer):
    """Serializer for Order model with service integration."""
    items = OrderItemSerializer(many=True, read_only=True)
    order_items = OrderItemCreateSerializer(many=True, write_only=True)

    class Meta:
        model = Order
        fields = [
            'id', 'user', 'total_price', 'status', 'created_at',
            'updated_at', 'items', 'order_items'
        ]
        read_only_fields = ['id', 'user', 'total_price', 'created_at', 'updated_at']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.service = OrderService()

    def validate_status(self, value):
        """Validate status changes."""
        if self.instance and self.instance.status == 'completed':
            raise serializers.ValidationError("Cannot modify a completed order.")
        if self.instance and self.instance.status == 'cancelled':
            raise serializers.ValidationError("Cannot modify a cancelled order.")
        return value

    def validate_order_items(self, value):
        """Validate order items."""
        if not value:
            raise serializers.ValidationError("Order must contain at least one item.")
        return value

    def create(self, validated_data):
        """Create order using service."""
        try:
            order_items = validated_data.pop('order_items')
            user = self.context['request'].user

            return self.service.create_order(
                user_id=user.id,
                items=order_items
            )
        except ValueError as e:
            raise serializers.ValidationError(str(e))

    def update(self, instance, validated_data):
        """Update order status using service."""
        try:
            user = self.context['request'].user
            status = validated_data.get('status', instance.status)

            return self.service.update_order_status(
                order_id=instance.id,
                status=status,
                user_id=user.id
            )
        except ValueError as e:
            raise serializers.ValidationError(str(e))
