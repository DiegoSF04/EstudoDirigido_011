from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

from .models import Bem
from .forms import BemForm


class BemListView(ListView):
    model = Bem
    template_name = "bens/list.html"
    context_object_name = "bens"
    paginate_by = 10

    def get_queryset(self):
        return (
            Bem.objects
            .select_related("categoria", "unidade", "sala")
            .order_by("nome")
        )


class BemCreateView(CreateView):
    model = Bem
    form_class = BemForm
    template_name = "bens/form.html"
    success_url = reverse_lazy("bens:list")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titulo"] = "Novo Bem"
        return ctx


class BemUpdateView(UpdateView):
    model = Bem
    form_class = BemForm
    template_name = "bens/form.html"
    success_url = reverse_lazy("bens:list")

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["titulo"] = "Editar Bem"
        return ctx


class BemDeleteView(DeleteView):
    model = Bem
    template_name = "bens/confirm_delete.html"
    success_url = reverse_lazy("bens:list")
