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
from rest_framework import routers
from api_telemetria.api import viewsets 

route = routers.DefaultRouter()
route.register(r'Marca', viewsets.MarcaViewSets, basename="Marca")
route.register(r'Modelo', viewsets.ModeloViewSets, basename="Modelo")
route.register(r'Veiculo', viewsets.VeiculoViewSets, basename="Veiculo")
route.register(r'UnidadeMedida', viewsets.UnidadeMedidaViewSets, basename="UnidadeMedida")
route.register(r'Medicao', viewsets.MedicaoViewSets, basename="Medição")
route.register(r'MedicaoVeiculo', viewsets.MedicaoVeiculoViewSets, basename="MediçãoVeiculo")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(route.urls))
]
