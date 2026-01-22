from django.contrib import admin
from django.urls import path, include
from core.views import home

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)

urlpatterns = [
    # Home (frontend)
    path("", home, name="home"),

    # Admin
    path("admin/", admin.site.urls),

    # API
    path("api/", include("core.urls")),

    # OpenAPI schema (JSON)
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),

    # Swagger UI
    path("docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="swagger-ui"),

    # Redoc
    path("redoc/", SpectacularRedocView.as_view(url_name="schema"), name="redoc"),

    # Apps
    path("categorias/", include(("categorias.urls", "categorias"), namespace="categorias")),
    path("bens/", include(("bens.urls", "bens"), namespace="bens")),

    # IMPORTANTE: com namespace (para funcionar {% url 'unidades:list' %} e {% url 'salas:list' %})
    path("unidades/", include(("unidades.urls", "unidades"), namespace="unidades")),
    path("salas/", include(("salas.urls", "salas"), namespace="salas")),
]
