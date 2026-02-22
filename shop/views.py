import csv
from datetime import datetime
from django.db.models import Count
from django.http import HttpResponse
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Order
from .serializers import OrderSerializer, OrderStatusSerializer

PRICES = {
    "Himsagar": 160,
    "Langra": 140,
    "Amrapali": 180,
    "Fazli": 125,
}

DELIVERY_CHARGE_BY_DISTRICT = {
    "Dhaka": 80,
    "Chattogram": 120,
    "Rajshahi": 60,
    "Khulna": 100,
    "Sylhet": 130,
    "Others": 150,
}


class OrderListCreateView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer

    def get_queryset(self):
        date_filter = self.request.query_params.get("date")
        queryset = Order.objects.all()
        if date_filter:
            queryset = queryset.filter(created_at__date=date_filter)
        return queryset

    def create(self, request, *args, **kwargs):
        payload = request.data.copy()
        mango_type = payload.get("mango_type")
        quantity = int(payload.get("quantity", 1))
        district = payload.get("district", "Others")

        unit_price = PRICES.get(mango_type, 0)
        delivery_charge = DELIVERY_CHARGE_BY_DISTRICT.get(district, 150)
        total_price = (unit_price * quantity) + delivery_charge

        serializer = self.get_serializer(data=payload)
        serializer.is_valid(raise_exception=True)
        order = serializer.save(
            unit_price=unit_price,
            delivery_charge=delivery_charge,
            total_price=total_price,
        )
        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


class OrderDetailView(generics.RetrieveUpdateAPIView):
    queryset = Order.objects.all()

    def get_serializer_class(self):
        if self.request.method in ["PATCH", "PUT"]:
            return OrderStatusSerializer
        return OrderSerializer


class DashboardView(APIView):
    def get(self, request):
        orders = Order.objects.all()
        total_orders = orders.count()
        delivered_orders = orders.filter(status=Order.STATUS_DELIVERED).count()

        repeat_group = (
            orders.values("phone", "email")
            .annotate(total=Count("id"))
            .filter(total__gt=1)
        )
        repeat_customers = repeat_group.count()

        return Response(
            {
                "total_orders": total_orders,
                "delivered_orders": delivered_orders,
                "repeat_customers": repeat_customers,
            }
        )


class OrderCSVExportView(APIView):
    def get(self, request):
        response = HttpResponse(content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="mango-orders-{datetime.now().date()}.csv"'

        writer = csv.writer(response)
        writer.writerow([
            "Date", "Name", "Phone", "Email", "Address", "Mango", "Quantity", "District", "Delivery Charge", "Total", "Status", "Note"
        ])

        for order in Order.objects.all().order_by("-created_at"):
            writer.writerow([
                order.created_at.isoformat(),
                order.full_name,
                order.phone,
                order.email,
                order.address,
                order.mango_type,
                order.quantity,
                order.district,
                order.delivery_charge,
                order.total_price,
                order.status,
                order.special_note,
            ])

        return response
