from django.db import transaction
from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from Products.models import Product
from .models import Order, OrderItem
from .serializers import OrderSerializer


class PlaceOrderView(generics.CreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):

        items = request.data.get("items", [])

        if not items:
            return Response(
                {"error": "No items provided"},
                status=status.HTTP_400_BAD_REQUEST
            )

        order = Order.objects.create(
            customer=request.user
        )

        total_price = 0

        for item in items:

            try:
                product = Product.objects.get(id=item["product"])
            except Product.DoesNotExist:
                return Response(
                    {"error": "Product not found"},
        status=status.HTTP_404_NOT_FOUND)
            
            quantity = item["quantity"]

            if product.stock < quantity:
                return Response(
                    {
                        "error": f"Not enough stock for {product.name}"
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            product.stock -= quantity
            product.save()

            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity
            )

            total_price += product.price * quantity

        order.total_price = total_price
        order.save()

        serializer = OrderSerializer(order)

        return Response(serializer.data)

class OrderHistoryView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(customer=self.request.user)