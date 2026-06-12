from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    # STATUS_CHOICES: Define se o post está guardado como rascunho ou publicado
    STATUS_CHOICES = (
        ('draft', 'Rascunho'),
        ('published', 'Publicado'),
    )

    title = models.CharField(max_length=200, verbose_name="Título")
    slug = models.SlugField(max_length=200, unique=True, verbose_name="URL Amigável")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blog_posts', verbose_name="Autor")
    body = models.TextField(verbose_name="Conteúdo")
    
    # Datas automáticas para controle do blog
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft', verbose_name="Status")

    class Meta:
        ordering = ('-created_at',) # Mostra os posts mais recentes primeiro
        verbose_name = "Post"
        verbose_name_plural = "Posts"

    def __str__(self):
        return self.title