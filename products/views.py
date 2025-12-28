from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.http import Http404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Product
from .serializers import ProductSerializer
from .services import ProductService


class ProductListCreateAPIView(APIView):
    """API view for listing and creating products."""
    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = ProductService()

    @swagger_auto_schema(
        operation_description="List all products",
        responses={200: ProductSerializer(many=True)},
        security=[{'Token': []}]
    )
    def get(self, request):
        """List all products."""
        products = self.service.get_all_products()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new product",
        request_body=ProductSerializer,
        responses={
            201: ProductSerializer,
            400: "Bad Request"
        },
        security=[{'Token': []}]
    )
    def post(self, request):
        """Create a new product."""
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            product = serializer.save()
            return Response(
                ProductSerializer(product).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductDetailAPIView(APIView):
    """API view for retrieving, updating and deleting a product."""
    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = ProductService()

    def get_object(self, pk):
        """Get product object or raise 404."""
        product = self.service.get_product(pk)
        if product is None:
            raise Http404
        return product

    @swagger_auto_schema(
        operation_description="Retrieve a product by ID",
        responses={
            200: ProductSerializer,
            404: "Product not found"
        },
        security=[{'Token': []}]
    )
    def get(self, request, pk):
        """Retrieve a product."""
        product = self.get_object(pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update a product",
        request_body=ProductSerializer,
        responses={
            200: ProductSerializer,
            400: "Bad Request",
            404: "Product not found"
        },
        security=[{'Token': []}]
    )
    def put(self, request, pk):
        """Update a product."""
        product = self.get_object(pk)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            product = serializer.save()
            return Response(ProductSerializer(product).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @swagger_auto_schema(
        operation_description="Delete a product",
        responses={
            204: "Product deleted",
            400: "Bad Request",
            404: "Product not found"
        },
        security=[{'Token': []}]
    )
    def delete(self, request, pk):
        """Delete a product."""
        product = self.get_object(pk)
        deleted = self.service.delete_product(pk)
        if deleted:
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(
            {"error": "Product could not be deleted"},
            status=status.HTTP_400_BAD_REQUEST
        )
