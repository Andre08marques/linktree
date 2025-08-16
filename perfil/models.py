from django.db import models
from django.utils.text import slugify

class Perfil(models.Model):
    nome = models.CharField(max_length=100)
    slug = models.SlugField(unique=True,null=True, help_text="Nome personalizado para a URL (ex: joao, maria)")
    bio = models.TextField(max_length=200)
    foto_perfil = models.ImageField(upload_to='perfis/')
    cor_primaria = models.CharField(max_length=7, default="#6366f1")
    cor_secundaria = models.CharField(max_length=7, default="#8b5cf6")
    cor_fundo = models.CharField(max_length=7, default="#0f172a")
    
    def __str__(self):
        return f"{self.nome} (@{self.slug})"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)

class Link(models.Model):
    perfil = models.ForeignKey(Perfil, on_delete=models.CASCADE, related_name='links')
    titulo = models.CharField(max_length=100)
    descricao = models.CharField(max_length=200, blank=True)
    url = models.URLField()
    icone = models.CharField(max_length=50, default="fas fa-link")
    ordem = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['ordem', 'id']
    
    def __str__(self):
        return self.titulo
