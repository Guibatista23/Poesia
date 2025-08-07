from django.db import models

class Poesia(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    conteudo = models.TextField()
    preco = models.DecimalField(max_digits=6, decimal_places=2)
    data_publicacao = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - por {self.autor}"