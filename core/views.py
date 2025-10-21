from datetime import date
import json

from django.shortcuts import render
from django.views import View
from django.views.generic import CreateView, UpdateView, DeleteView, ListView
from django.urls import reverse_lazy

from .models import Prova, Tarefa
from .forms import ProvaForm, TarefaForm


# ===== PÁGINA INICIAL =====
class IndexView(View):
    def get(self, request):
        hoje = date.today()

        tarefas_proximas = (
            Tarefa.objects
            .filter(data_entrega__gte=hoje)
            .order_by('data_entrega')[:5]
        )
        provas_proximas = (
            Prova.objects
            .filter(data__gte=hoje)
            .order_by('data')[:5]
        )

        context = {
            "tarefas_proximas": tarefas_proximas,
            "provas_proximas": provas_proximas,
        }
        return render(request, "core/index.html", context)


# ===== ADMIN =====
def admin_page(request):
    return render(request, "core/admin_page.html")


# ===== PROVAS =====
class ProvaListView(ListView):
    model = Prova
    template_name = "core/prova_list.html"
    context_object_name = "provas"
    ordering = ["data"]


class ProvaCreateView(CreateView):
    model = Prova
    form_class = ProvaForm
    template_name = "core/prova_form.html"
    success_url = reverse_lazy("provas")


class ProvaUpdateView(UpdateView):
    model = Prova
    form_class = ProvaForm
    template_name = "core/prova_form.html"
    success_url = reverse_lazy("provas")


class ProvaDeleteView(DeleteView):
    model = Prova
    template_name = "core/prova_confirm_delete.html"
    success_url = reverse_lazy("provas")


# ===== TAREFAS =====
class TarefaListView(ListView):
    model = Tarefa
    template_name = "core/tarefa_list.html"
    context_object_name = "tarefas"
    ordering = ["data_entrega"]


class TarefaCreateView(CreateView):
    model = Tarefa
    form_class = TarefaForm
    template_name = "core/tarefa_form.html"
    success_url = reverse_lazy("tarefas")


class TarefaUpdateView(UpdateView):
    model = Tarefa
    form_class = TarefaForm
    template_name = "core/tarefa_form.html"
    success_url = reverse_lazy("tarefas")


class TarefaDeleteView(DeleteView):
    model = Tarefa
    template_name = "core/tarefa_confirm_delete.html"
    success_url = reverse_lazy("tarefas")


# ===== CALENDÁRIO =====
class CalendarioView(View):
    """
    Gera o calendário com provas e tarefas.
    O template usa JavaScript puro para renderizar os eventos.
    """
    def get(self, request):
        provas = Prova.objects.all()
        tarefas = Tarefa.objects.all()

        eventos = []

        for prova in provas:
            if prova.data:  # garante que há data
                eventos.append({
                    "title": f"Prova: {prova.disciplina}",
                    "start": prova.data.strftime("%Y-%m-%d"),
                    "color": "#dc3545",  # vermelho
                })

        for tarefa in tarefas:
            if tarefa.data_entrega:
                eventos.append({
                    "title": f"Tarefa: {tarefa.titulo}",
                    "start": tarefa.data_entrega.strftime("%Y-%m-%d"),
                    "color": "#0d6efd",  # azul
                })

        return render(
            request,
            "core/calendario.html",
            {"eventos": json.dumps(eventos)}
        )
