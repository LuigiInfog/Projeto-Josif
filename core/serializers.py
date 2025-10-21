# serializers.py
from rest_framework import serializers
from .models import Tarefa, Prova

class TarefaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tarefa
        fields = ['id', 'titulo', 'data_entrega']

class ProvaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prova
        fields = ['id', 'disciplina', 'data']
