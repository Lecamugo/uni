# from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect


def home_view(request):
    """Redirect to dashboard if authenticated, otherwise redirect to login"""
    if request.user.is_authenticated:
        return redirect("dashboard:home")
    else:
        return redirect("accounts:login")


urlpatterns = [
    path("", home_view, name="home"),  # Root URL
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("dashboard/", include("dashboard.urls")),
    path("clientes/", include("clientes.urls")),
    path("mascotas/", include("mascotas.urls")),
    path("citas-medicas/", include("citas_medicas.urls")),
    path("spa-peludo/", include("spa_peludo.urls")),
]
