from django.urls import path
from .views import DashboardView, OrderCSVExportView, OrderDetailView, OrderListCreateView

urlpatterns = [
    path("orders/", OrderListCreateView.as_view(), name="orders-list-create"),
    path("orders/<int:pk>/", OrderDetailView.as_view(), name="orders-detail"),
    path("orders/export/csv/", OrderCSVExportView.as_view(), name="orders-export-csv"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
]
