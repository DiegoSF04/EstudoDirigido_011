from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from django.urls import reverse_lazy
from .models import Sala
from bens.models import Bem
from .forms import SalaForm

class SalaCreateView(CreateView):
    model = Sala
    form_class = SalaForm
    template_name = 'salas/sala_form.html'
    success_url = reverse_lazy('salas:list') # Redireciona para a lista após salvar

class SalaListView(ListView):
    model = Sala
    template_name = "salas/list.html"
    context_object_name = "salas"
    paginate_by = 10

    def get_queryset(self):
        # traz a unidade junto para exibir na tabela sem consultas extras
        return Sala.objects.select_related("unidade").order_by("nome")
    
class SalaUpdateView(UpdateView):
    model = Sala
    form_class = SalaForm
    template_name = 'salas/sala_form.html' # Reutiliza o mesmo HTML da criação
    success_url = reverse_lazy('salas:list')

class SalaDeleteView(DeleteView):
    model = Sala
    template_name = 'salas/sala_confirm_delete.html' # Template de confirmação
    success_url = reverse_lazy('salas:list')    


class SalaDetailView(DetailView):
    model = Sala
    template_name = "salas/detail.html"
    context_object_name = "sala"

    def get_queryset(self):
        # traz a unidade junto para breadcrumb sem consultas extras
        return Sala.objects.select_related("unidade")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # bens da sala selecionada
        context["bens"] = (
            Bem.objects
            .filter(sala=self.object)
            .select_related("sala", "unidade")
            .order_by("nome")
        )

        return context

