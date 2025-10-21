from django import forms
from .models import Tarefa, Prova

class ProvaForm(forms.ModelForm):
    class Meta:
        model = Prova
        fields = ['estudante', 'disciplina', 'data', 'observacoes']
        widgets = {
            'data': forms.DateInput(attrs={'type': 'date'}),
            'observacoes': forms.Textarea(attrs={'rows': 3}),
        }


class TarefaForm(forms.ModelForm):
    class Meta:
        model = Tarefa
        fields = ['estudante', 'titulo', 'descricao', 'data_entrega', 'prioridade', 'status']
        widgets = {
            'data_entrega': forms.DateInput(attrs={'type': 'date'}),
            'descricao': forms.Textarea(attrs={'rows': 3}),
        }

class ProvaForm(forms.ModelForm):
    class Meta:
        model = Prova
        fields = ['estudante', 'disciplina', 'data', 'observacoes']
        widgets = {
            'data': forms.DateInput(attrs={'type': 'date'}),
            'observacoes': forms.Textarea(attrs={'rows': 3}),
        }
