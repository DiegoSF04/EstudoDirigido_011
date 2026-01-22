from django.shortcuts import render
from django.contrib.auth import authenticate, login
from django.http import JsonResponse

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import generics

from drf_spectacular.utils import extend_schema

from .models import Unidade, Sala, Status, Bem, Categoria
from .serializers import (
    UnidadeSerializer,
    SalaSerializer,
    StatusSerializer,
    BemSerializer,
    CategoriaSerializer,
)


def home(request):
    """
    Página inicial (Frontend).
    Renderiza templates/home.html (SB Admin 2).
    """
    return render(request, "home.html")


class UnidadeListCreate(generics.ListCreateAPIView):
    queryset = Unidade.objects.all()
    serializer_class = UnidadeSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


@extend_schema(
    tags=["Unidades"],
    summary="Lista e cria Unidades",
    description="Endpoint para listagem e criação de unidades.",
)
class UnidadeDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Unidade.objects.all()
    serializer_class = UnidadeSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


class SalaListCreate(generics.ListCreateAPIView):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


@extend_schema(
    tags=["Salas"],
    summary="Detalhe, atualização e exclusão de salas",
    description="Endpoint para manipulação individual de uma sala.",
)
class SalaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


class StatusListCreate(generics.ListCreateAPIView):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


@extend_schema(
    tags=["Status"],
    summary="Detalhe, atualização e exclusão de status",
    description="Endpoint para manipulação individual de um status de bem.",
)
class StatusDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


@extend_schema(
    tags=["Bens"],
    summary="Lista e cria bens",
    description="Endpoint para listagem e criação de bens patrimoniais.",
)
class BemListCreate(generics.ListCreateAPIView):
    queryset = Bem.objects.all()
    serializer_class = BemSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


class BemDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Bem.objects.all()
    serializer_class = BemSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


@extend_schema(
    tags=["Categorias"],
    summary="Lista e cria categorias",
    description="Endpoint para listagem e criação de categorias.",
)
class CategoriaListCreate(generics.ListCreateAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


@extend_schema(
    tags=["Categorias"],
    summary="Detalhe, atualização e exclusão de categorias",
    description="Endpoint para manipulação individual de uma categoria.",
)
class CategoriaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.request.method == "GET":
            return [AllowAny()]
        return [IsAuthenticated()]


@api_view(["POST"])
@permission_classes([AllowAny])
def api_login(request):
    """
    Login via API (sessão).
    Espera JSON: {"username": "...", "password": "..."}
    """
    username = request.data.get("username")
    password = request.data.get("password")

    user = authenticate(request, username=username, password=password)
    if user is None:
        return JsonResponse({"detail": "Credenciais inválidas"}, status=400)

    login(request, user)
    return JsonResponse({"detail": "Login realizado com sucesso"}, status=200)
