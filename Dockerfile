# Використовуємо офіційний образ Python
FROM python:3.11-slim

# Встановлюємо робочу директорію
WORKDIR /app

# Копіюємо файл залежностей та встановлюємо їх
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копіюємо решту коду застосунку
COPY . .

# Порт, який використовує Uvicorn
EXPOSE 8000

# Команда для запуску API визначається в docker-compose.yml