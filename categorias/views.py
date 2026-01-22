from django.shortcuts import render

from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Categoria
from .forms import CategoriaForm


class CategoriaListView(ListView):
    model = Categoria
    template_name = "categorias/list.html"
    context_object_name = "categorias"
    paginate_by = 10  # pode ajustar


class CategoriaCreateView(CreateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = "categorias/form.html"
    success_url = reverse_lazy("categorias:list")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titulo"] = "Nova categoria"
        return ctx


class CategoriaUpdateView(UpdateView):
    model = Categoria
    form_class = CategoriaForm
    template_name = "categorias/form.html"
    success_url = reverse_lazy("categorias:list")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titulo"] = "Editar categoria"
        return ctx


class CategoriaDeleteView(DeleteView):
    model = Categoria
    template_name = "categorias/confirm_delete.html"
    success_url = reverse_lazy("categorias:list")

