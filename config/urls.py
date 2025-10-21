from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views

from core.views import (
    IndexView, admin_page, CalendarioView,
    TarefaListView, TarefaCreateView, TarefaUpdateView, TarefaDeleteView,
    ProvaListView, ProvaCreateView, ProvaUpdateView, ProvaDeleteView,
)

urlpatterns = [
    # Administração Django
    path("admin/", admin.site.urls),

    # Páginas gerais
    path("", IndexView.as_view(), name="index"),
    path("admin-page/", admin_page, name="admin_page"),
    path("calendario/", CalendarioView.as_view(), name="calendario"),

    # Tarefas
    path("tarefas/", TarefaListView.as_view(), name="tarefas"),
    path("tarefas/nova/", TarefaCreateView.as_view(), name="tarefa_nova"),
    path("tarefas/<int:pk>/editar/", TarefaUpdateView.as_view(), name="tarefa_editar"),
    path("tarefas/<int:pk>/excluir/", TarefaDeleteView.as_view(), name="tarefa_excluir"),

    # Provas
    path("provas/", ProvaListView.as_view(), name="provas"),
    path("provas/nova/", ProvaCreateView.as_view(), name="prova_nova"),
    path("provas/<int:pk>/editar/", ProvaUpdateView.as_view(), name="prova_editar"),
    path("provas/<int:pk>/excluir/", ProvaDeleteView.as_view(), name="prova_excluir"),

    # Autenticação
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="core/login.html"),
        name="login",
    ),
    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page="index"),
        name="logout",
    ),
]
