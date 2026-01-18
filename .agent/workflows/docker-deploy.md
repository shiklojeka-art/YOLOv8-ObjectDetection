---
description: Швидке розгортання Docker контейнерів
---
// turbo-all

# Workflow: Docker Deploy

Швидке створення та запуск Docker контейнерів.

## Кроки:

1. Перевірити Docker:
```bash
docker --version
docker-compose --version
```

2. Створити Dockerfile:
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py"]
```

3. Створити docker-compose.yml:
```yaml
version: '3.8'
services:
  app:
    build: .
    ports:
      - "8080:8080"
    volumes:
      - .:/app
```

4. Запустити:
```bash
docker-compose up --build -d
docker-compose logs -f
```

5. Зупинити:
```bash
docker-compose down
```
