from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Campos que vão aparecer como colunas na lista de posts
    list_display = ('title', 'slug', 'author', 'status', 'created_at')
    
    # Filtros laterais para facilitar a navegação
    list_filter = ('status', 'created_at', 'author')
    
    # Campos que podem ser usados na barra de busca
    search_fields = ('title', 'body')
    
    # Preenche o campo Slug automaticamente enquanto você digita o Título
    prepopulated_fields = {'slug': ('title',)}
    
    # Facilita a seleção do autor usando uma barra de busca em vez de um menu dropdown longo
    raw_id_fields = ('author',)
    
    # Permite ordenar por data de criação de forma explícita
    date_hierarchy = 'created_at'
    
    ordering = ('status', '-created_at')