from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_ordenes, name='lista_ordenes'),
    path('orden/nueva/', views.reportar_falla, name='reportar_falla'),
    path('orden/<int:pk>/gestionar/', views.gestionar_orden, name='gestionar_orden'),
    # RUTA DE LA API:
    path('api/ordenes/', views.api_lista_ordenes, name='api_lista_ordenes'),
]