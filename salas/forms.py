from django import forms
from .models import Sala

class SalaForm(forms.ModelForm):
    class Meta:
        model = Sala
        fields = ['nome', 'unidade'] # Campos que você definiu no models.py
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Adiciona a classe do Bootstrap para ficar bonito
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'