FROM python:3.11-alpine

# Evita que o Python gere arquivos desnecessários (.pyc)
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /code

# Instala ferramentas do sistema necessárias para o banco de dados
RUN apk update && apk add --no-cache gcc musl-dev postgresql-dev

# Copia e instala as dependências do Python
COPY requirements.txt /code/
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código do projeto para dentro do contêiner
COPY . /code/
