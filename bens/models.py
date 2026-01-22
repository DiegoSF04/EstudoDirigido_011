from django.db import models
from unidades.models import Unidade
from salas.models import Sala
from categorias.models import Categoria


class Bem(models.Model):
    nome = models.CharField("Nome", max_length=100, unique=True)
    tombo = models.CharField("Tombo", max_length=50, unique=True)

    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="bens",
        null=True,
        blank=True,
        verbose_name="Categoria",
    )

    sala = models.ForeignKey(
        Sala,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="bens",
        verbose_name="Sala",
    )

    unidade = models.ForeignKey(
        Unidade,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="bens",
        verbose_name="Unidade",
    )

    class Meta:
        verbose_name = "Bem"
        verbose_name_plural = "Bens"
        ordering = ["nome"]

    def __str__(self):
        return self.nome
