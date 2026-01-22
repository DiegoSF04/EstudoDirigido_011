from django.urls import path
from . import views

app_name = "categorias"

urlpatterns = [
    path("", views.CategoriaListView.as_view(), name="list"),
    path("nova/", views.CategoriaCreateView.as_view(), name="create"),
    path("<int:pk>/editar/", views.CategoriaUpdateView.as_view(), name="update"),
    path("<int:pk>/excluir/", views.CategoriaDeleteView.as_view(), name="delete"),
]
