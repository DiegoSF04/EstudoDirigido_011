from django.urls import path
from drf_spectacular.utils import extend_schema
from .views import (
    api_login,
    UnidadeListCreate,
    UnidadeDetail,
    SalaListCreate,
    SalaDetail,
    StatusListCreate,
    StatusDetail,
    BemListCreate,
    BemDetail,
    CategoriaListCreate,
    CategoriaDetail
    
)
from .serializers import LoginSerializer 


login_view_schema = extend_schema(
    request=LoginSerializer, 
    responses={200: {"detail": "Login realizado com sucesso"}, 400: {"detail": "Credenciais inválidas"}},
)(api_login) 

urlpatterns = [
    path("unidades/", UnidadeListCreate.as_view()),
    path("unidades/<int:pk>/", UnidadeDetail.as_view()),
    path("salas/", SalaListCreate.as_view()),
    path("salas/<int:pk>/", SalaDetail.as_view()),
    path("status/", StatusListCreate.as_view()),
    path("status/<int:pk>/", StatusDetail.as_view()),
    path("bens/", BemListCreate.as_view()),
    path("bens/<int:pk>/", BemDetail.as_view()),
    path("categorias/", CategoriaListCreate.as_view()),
    path("categorias/<int:pk>/", CategoriaDetail.as_view()),
    path("login/", login_view_schema, name="api_login")
]  
