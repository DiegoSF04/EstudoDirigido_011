from django import forms
from .models import Bem


class BemForm(forms.ModelForm):
    class Meta:
        model = Bem
        fields = ["nome", "tombo", "categoria", "unidade", "sala"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Aplica 'form-control' em todos os campos para manter o padrão Bootstrap
        for field in self.fields.values():
            classes = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (classes + " form-control").strip()
