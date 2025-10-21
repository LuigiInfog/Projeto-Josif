from django.db import models

class Cidade(models.Model):
    nome = models.CharField(max_length=100)
    uf = models.CharField(max_length=2)

    def __str__(self):
        return f'{self.nome} - {self.uf}'

class Estudante(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    cidade = models.ForeignKey(Cidade, on_delete=models.CASCADE)

    def __str__(self):
        return self.nome

class Tarefa(models.Model):
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE)
    titulo = models.CharField(max_length=100)
    descricao = models.TextField()
    data_entrega = models.DateField()
    prioridade = models.CharField(max_length=20, choices=[('alta', 'Alta'), ('media', 'Média'), ('baixa', 'Baixa')])
    status = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo

class Prova(models.Model):
    estudante = models.ForeignKey(Estudante, on_delete=models.CASCADE)
    disciplina = models.CharField(max_length=100)
    data = models.DateField()
    observacoes = models.TextField(blank=True)

    def __str__(self):
        return f'{self.disciplina} - {self.data}'
