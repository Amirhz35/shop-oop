#!/usr/bin/env python
"""
Script to create sample data for testing the shop API.
"""
import os
import sys
import django

# Add the project directory to the Python path
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shop_project.settings')

# Setup Django
django.setup()

from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from products.models import Product

def create_sample_data():
    """Create sample users and products for testing."""

    # Create sample user
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={
            'email': 'test@example.com',
            'first_name': 'Test',
            'last_name': 'User'
        }
    )
    if created:
        user.set_password('testpass123')
        user.save()
        Token.objects.get_or_create(user=user)
        print(f"Created user: {user.username}")

    # Create sample products
    products_data = [
        {
            'name': 'Laptop',
            'description': 'High-performance laptop for work and gaming',
            'price': 1299.99,
            'stock': 10
        },
        {
            'name': 'Mouse',
            'description': 'Wireless optical mouse',
            'price': 29.99,
            'stock': 50
        },
        {
            'name': 'Keyboard',
            'description': 'Mechanical gaming keyboard',
            'price': 89.99,
            'stock': 25
        },
        {
            'name': 'Monitor',
            'description': '27-inch 4K display',
            'price': 399.99,
            'stock': 15
        }
    ]

    for product_data in products_data:
        product, created = Product.objects.get_or_create(
            name=product_data['name'],
            defaults=product_data
        )
        if created:
            print(f"Created product: {product.name} - ${product.price}")

    print("\nSample data created successfully!")
    print("\nTest credentials:")
    print("Username: testuser")
    print("Password: testpass123")
    print("\nAPI Endpoints:")
    print("Swagger UI: http://127.0.0.1:8000/swagger/")
    print("Login: POST /api/auth/login/")
    print("Products: GET /api/products/")
    print("Orders: POST /api/orders/")

if __name__ == '__main__':
    create_sample_data()
