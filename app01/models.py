from django.db import models

# Create your models here.

class Alunos(models.Model):
    matricula = models.IntegerField()
    nome = models.CharField(max_length=100, null=False, blank=False)
    situacao_matricula = models.BooleanField()