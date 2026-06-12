import os
from pathlib import Path
# O Django vai ler a URL de conexão que definimos no docker-compose.yml
import dj_database_url

# BASE_DIR: Define o caminho absoluto da raiz do seu projeto no sistema de arquivos.
# No Docker, isso apontará para a pasta de trabalho mapeada dentro do container (ex: /app).
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://djangoproject.com

# SECRET_KEY: Uma chave criptográfica única usada para garantir a segurança dos dados.
# É usada para assinar sessões, tokens de redefinição de senha e cookies de proteção.
# ATENÇÃO: Em produção, nunca a deixe exposta no código. Use os.environ.get('SECRET_KEY').
SECRET_KEY = "django-insecure-dx-o$w+(jblm9mv3(-eg7&2!%znibh9&ff#+*-184^*6-sqbcu"

# DEBUG: Ativa ou desativa as telas detalhadas de erro no navegador.
# Em True, ajuda no desenvolvimento, mas consome memória e vaza dados estruturais do código.
# NUNCA deixe em True em ambiente de produção/servidor web real.
DEBUG = True

# ALLOWED_HOSTS: Uma lista de strings representando os nomes de domínio/IP que este site pode servir.
# DOCKER TIP: '*' permite conexões de qualquer host. Essencial para desenvolvimento no Docker,
# pois as requisições chegam através do mapeamento de portas do container.
ALLOWED_HOSTS = ["*"]


# Application definition

# INSTALLED_APPS: Lista de módulos/aplicativos do Django que estão ativos no projeto.
# Inclui os pacotes nativos do Django e os apps customizados que você criar.
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    
    # Seus aplicativos customizados abaixo:
    "posts",
]

# MIDDLEWARE: Uma estrutura de plugins que processa as requisições (requests) e respostas (responses)
# globalmente. Eles cuidam de segurança, sessões, autenticação e proteção contra ataques (CSRF, XSS).
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# ROOT_URLCONF: Indica o caminho do arquivo Python que funciona como o roteador principal
# de URLs do seu projeto. É onde o Django começará a procurar as rotas do site.
ROOT_URLCONF = "setup.urls"

# TEMPLATES: Configura o motor de renderização de páginas HTML do Django.
# Define onde os arquivos de template ficam guardados e quais processadores de contexto estão ativos.
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# WSGI_APPLICATION: Define o ponto de entrada para servidores web compatíveis com WSGI 
# (como Gunicorn ou uWSGI) para que consigam rodar a sua aplicação em produção.
WSGI_APPLICATION = "setup.wsgi.application"


# Database
# https://djangoproject.com

# DATABASES: Configuração das conexões com bancos de dados.
# DOCKER TIP: O dj_database_url mapeia automaticamente as credenciais do banco.
# O 'DATABASE_URL' deve ser passado via 'environment' no docker-compose.yml.
# Exemplo de formato: postgres://usuario:senha@nome_do_servico_db:5432/nome_do_banco
DATABASES = {
    "default": dj_database_url.config(
        default="postgres://blog_user:blog_password@db:5432/blog_db",
        conn_max_age=600,
    )
}
# Password validation
# https://djangoproject.com

# AUTH_PASSWORD_VALIDATORS: Lista de regras de validação para criação de senhas de usuários.
# Garante que as senhas criadas obedeçam a critérios mínimos de segurança (tamanho, complexidade, etc).
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# Internationalization
# https://djangoproject.com

# LANGUAGE_CODE: Define o idioma padrão da interface administrativa e das mensagens do Django.
LANGUAGE_CODE = "en-us"

# TIME_ZONE: Define o fuso horário padrão que o Django usará para gerenciar datas e horas.
TIME_ZONE = "UTC"

# USE_I18N: Ativa o sistema de internacionalização e tradução do Django para múltiplos idiomas.
USE_I18N = True

# USE_TZ: Força o Django a salvar as datas no banco de dados usando o fuso horário UTC (altamente recomendado).
USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://djangoproject.com

# STATIC_URL: A URL pública que o navegador utilizará para acessar arquivos estáticos (ex: /static/css/style.css).
STATIC_URL = "static/"

# DOCKER TIP: Defina STATIC_ROOT se for rodar o comando 'collectstatic' dentro do container.
# Isso armazena os arquivos estáticos unificados para serviços como Nginx servirem em produção.
# STATIC_ROOT = BASE_DIR / "staticfiles"


# Default primary key field type
# https://djangoproject.com

# DEFAULT_AUTO_FIELD: Define o tipo de dado padrão que o Django usará para criar chaves primárias (IDs)
# automáticas nas tabelas de modelos que não definirem uma explicitamente. BigAutoField usa inteiros de 64 bits.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"


# Caches
# CACHES: Configuração dos sistemas de armazenamento em cache para acelerar a performance do site.
# DOCKER TIP: O host 'redis' mapeia diretamente o nome do serviço definido no seu docker-compose.yml.
# A rede interna do Docker (Docker Network) resolve esse nome como o endereço IP do container do Redis.
# ATENÇÃO: Requer o pacote 'django-redis' instalado no ambiente.
CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": os.environ.get("REDIS_URL", "redis://redis:6379/1"),
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
        },
    }
}
