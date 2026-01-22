from django.urls import path
from . import views

# O app_name é fundamental para que o reverse_lazy("bens:list") funcione
app_name = "bens"

urlpatterns = [
    path("", views.BemListView.as_view(), name="list"),
    path("novo/", views.BemCreateView.as_view(), name="create"),
    path("editar/<int:pk>/", views.BemUpdateView.as_view(), name="update"),
    path("excluir/<int:pk>/", views.BemDeleteView.as_view(), name="delete"),
]