from django.db import models
from unidades.models import Unidade

class Sala(models.Model):
    nome = models.CharField(max_length=100)
    unidade = models.ForeignKey(
        Unidade,
        on_delete=models.CASCADE,
        related_name="salas"
    )

    def __str__(self):
        return f"{self.nome} - {self.unidade.nome}"



