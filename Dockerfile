FROM python:3.11-slim

WORKDIR /app

# Copia apenas dependências primeiro (melhor cache)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copia código-fonte e testes
COPY src ./src
COPY tests ./tests

# Garante que o Python encontre o pacote
ENV PYTHONPATH=/app/src

CMD ["python"]
