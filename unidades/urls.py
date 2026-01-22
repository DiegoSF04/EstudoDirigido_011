from django.urls import path
from . import views

app_name = 'unidades'

urlpatterns = [
    # Lista
    path('', views.UnidadeListView.as_view(), name='list'),

    # Detalhe (SALAS DA UNIDADE)
    path('<int:pk>/', views.UnidadeDetailView.as_view(), name='detail'),

    # CRUD
    path('novo/', views.UnidadeCreateView.as_view(), name='create'),
    path('editar/<int:pk>/', views.UnidadeUpdateView.as_view(), name='update'),
    path('excluir/<int:pk>/', views.UnidadeDeleteView.as_view(), name='delete'),
]
