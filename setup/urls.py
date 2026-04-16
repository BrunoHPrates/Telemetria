"""
URL configuration for setup project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from api_telemetria.api import viewsets 
from rest_framework import routers, permissions
from drf_yasg import openapi
from drf_yasg.views import get_schema_view
from django.conf.urls.static import static
from django.conf import settings

schema_view = get_schema_view(
    openapi.Info(
        title="API para telemetria de veículos agrícolas",  # Título := nome do sistema
        default_version='v1',  # versão da API
        description="Sistema para cadastro e controle por telemetria de frota de veículos agrícolas",  # descrição do sistema
        terms_of_service="https://www.google.com/policies/terms/",  # se tiver um termo colocar o link
        contact=openapi.Contact(email='contato@teste.com'),
        license=openapi.License(name='OpenSource'),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

route = routers.DefaultRouter()
route.register(r'Marca', viewsets.MarcaViewSets, basename="Marca")
route.register(r'Modelo', viewsets.ModeloViewSets, basename="Modelo")
route.register(r'Veiculo', viewsets.VeiculoViewSets, basename="Veiculo")
route.register(r'UnidadeMedida', viewsets.UnidadeMedidaViewSets, basename="UnidadeMedida")
route.register(r'Medicao', viewsets.MedicaoViewSets, basename="Medição")
route.register(r'MedicaoVeiculo', viewsets.MedicaoVeiculoViewSets, basename="MediçãoVeiculo")
route.register(r'MedicaoTemp', viewsets.MedicaoVeiculoTempViewSets, basename="MediçãoTemp")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(route.urls)),
    path("medicoes/importar-csv/", viewsets.ImportarMedicaoCSVViewSet.as_view(), name="importar-medicoes-csv"),
]

urlpatterns += [
    path('swagger.json/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'), 
]