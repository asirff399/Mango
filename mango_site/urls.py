from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path


def api_home(request):
    return JsonResponse(
        {
            "message": "Mango Bazar API is running",
            "region": "Chapainawabganj",
            "quality": "100% local, naturally ripened"
        }
    )


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("shop.urls")),
    path("", api_home, name="api-home"),
]
