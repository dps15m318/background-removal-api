FROM python:3.12-slim

WORKDIR /app


# Устанавливаем системные зависимости
RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*


# Копируем зависимости
COPY requirements.txt .


# Устанавливаем Python зависимости
RUN pip install --no-cache-dir -r requirements.txt


# Копируем приложение
COPY main.py .
COPY model.py .


# Порт FastAPI
EXPOSE 5000


# Запуск сервера
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "5000"]