from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.http import Http404
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Order
from .serializers import OrderSerializer
from .services import OrderService


class OrderListCreateAPIView(APIView):
    """API view for listing and creating orders."""
    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = OrderService()

    @swagger_auto_schema(
        operation_description="List all orders for the authenticated user",
        responses={200: OrderSerializer(many=True)},
        security=[{'Token': []}]
    )
    def get(self, request):
        """List all orders for the authenticated user."""
        orders = self.service.get_user_orders(request.user.id)
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Create a new order",
        request_body=OrderSerializer,
        responses={
            201: OrderSerializer,
            400: "Bad Request"
        },
        security=[{'Token': []}]
    )
    def post(self, request):
        """Create a new order."""
        serializer = OrderSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            order = serializer.save()
            return Response(
                OrderSerializer(order).data,
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class OrderDetailAPIView(APIView):
    """API view for retrieving and updating an order."""
    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = OrderService()

    def get_object(self, pk, user):
        """Get order object for user or raise 404."""
        order = self.service.get_order(pk, user.id)
        if order is None:
            raise Http404
        return order

    @swagger_auto_schema(
        operation_description="Retrieve an order by ID",
        responses={
            200: OrderSerializer,
            404: "Order not found"
        },
        security=[{'Token': []}]
    )
    def get(self, request, pk):
        """Retrieve an order."""
        order = self.get_object(pk, request.user)
        serializer = OrderSerializer(order)
        return Response(serializer.data)

    @swagger_auto_schema(
        operation_description="Update order status",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            properties={
                'status': openapi.Schema(
                    type=openapi.TYPE_STRING,
                    enum=['pending', 'completed', 'cancelled'],
                    description="New order status"
                )
            }
        ),
        responses={
            200: OrderSerializer,
            400: "Bad Request",
            404: "Order not found"
        },
        security=[{'Token': []}]
    )
    def patch(self, request, pk):
        """Update order status."""
        order = self.get_object(pk, request.user)

        # Only allow status updates
        allowed_fields = {'status'}
        data = {k: v for k, v in request.data.items() if k in allowed_fields}

        serializer = OrderSerializer(order, data=data, partial=True, context={'request': request})
        if serializer.is_valid():
            order = serializer.save()
            return Response(OrderSerializer(order).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
