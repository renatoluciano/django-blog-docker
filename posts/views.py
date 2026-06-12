from django.shortcuts import render, get_object_or_404
from .models import Post

def post_list(request):
    # Busca apenas os posts que foram marcados como 'Publicado'
    posts = Post.objects.filter(status='published')
    return render(request, 'posts/list.html', {'posts': posts})

def post_detail(request, slug):
    # Busca o post pelo slug único ou retorna um erro 404 (Não Encontrado)
    post = get_object_or_404(Post, slug=slug, status='published')
    return render(request, 'posts/detail.html', {'post': post})