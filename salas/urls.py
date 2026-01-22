from django.urls import path
from . import views

app_name = "salas"

urlpatterns = [
    # Lista de salas (para o sidebar: {% url 'salas:list' %})
    path("", views.SalaListView.as_view(), name="list"),

    # Detalhe da sala: mostra os bens que estão nela
    path("<int:pk>/", views.SalaDetailView.as_view(), name="detail"),
    
    path('<int:pk>/editar/', views.SalaUpdateView.as_view(), name='update'),
    
    path('<int:pk>/excluir/', views.SalaDeleteView.as_view(), name='delete'),

    path('novo/', views.SalaCreateView.as_view(), name='create'),
]

