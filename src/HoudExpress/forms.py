from django import forms
from .models import guias

class GuiaForm(forms.ModelForm):
    class Meta:
        model = guias
        fields = ['origen', 'destino', 'destinatario', 'estado_inicial']
        widgets = {
            'origen': forms.TextInput(attrs={'class': 'registroDeGuias__input'}),
            'destino': forms.TextInput(attrs={'class': 'registroDeGuias__input'}),
            'destinatario': forms.TextInput(attrs={'class': 'registroDeGuias__input'}),
            'estado_inicial': forms.Select(attrs={'class': 'registroDeGuias__input'}),
        }