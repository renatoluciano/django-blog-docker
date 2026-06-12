from django.contrib import admin
from django.urls import path, include  # Adicionado o 'include'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('posts.urls', namespace='posts')),  # Conecta as URLs do app posts
]