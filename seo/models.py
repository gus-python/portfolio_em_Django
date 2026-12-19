from django.db import models

class Textos_SEO(models.Model):
    titulo = models.CharField(max_length=350)
    cliente = models.CharField(max_length=350)
    segmento = models.CharField(max_length=350)
    link = models.URLField(max_length=500,blank=True,null=True)
    def __str__(self):
        return f"{self.titulo} - {self.cliente}"

class Descricao(models.Model):
    cliente_desc = models.CharField(max_length=400)
    desc_txt = models.TextField(blank=True, null=True)
    def __str__(self):
        return f"{self.cliente_desc}"

class cod_python(models.Model):
    titulo = models.CharField(max_length=600)
    codigo = models.URLField(max_length= 600)
    def __str__(self):
        return f"{self.titulo}"