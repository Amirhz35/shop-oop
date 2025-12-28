from rest_framework import serializers
from .models import Product
from .services import ProductService


class ProductSerializer(serializers.ModelSerializer):
    """Serializer for Product model with service integration."""

    class Meta:
        model = Product
        fields = ['id', 'name', 'description', 'price', 'stock', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.service = ProductService()

    def validate_price(self, value):
        """Validate price is positive."""
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than zero.")
        return value

    def validate_stock(self, value):
        """Validate stock is not negative."""
        if value < 0:
            raise serializers.ValidationError("Stock cannot be negative.")
        return value

    def validate_name(self, value):
        """Validate name is not empty."""
        if not value.strip():
            raise serializers.ValidationError("Name cannot be empty.")
        return value.strip()

    def create(self, validated_data):
        """Create product using service."""
        try:
            return self.service.create_product(
                name=validated_data['name'],
                description=validated_data.get('description', ''),
                price=validated_data['price'],
                stock=validated_data['stock']
            )
        except ValueError as e:
            raise serializers.ValidationError(str(e))

    def update(self, instance, validated_data):
        """Update product using service."""
        try:
            return self.service.update_product(
                product_id=instance.id,
                **validated_data
            )
        except ValueError as e:
            raise serializers.ValidationError(str(e))
