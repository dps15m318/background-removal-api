# Background Removal API

Веб-сервис для автоматического удаления фона с изображений.

## Возможности

- загрузка изображений JPG, PNG, WEBP;
- удаление фона с помощью нейронной сети;
- возврат изображения PNG с прозрачным фоном;
- REST API;
- запуск через Docker.

## Технологии

- Python 3.12
- FastAPI
- rembg
- U2-Net
- ONNX Runtime
- Pillow
- Docker

## Запуск через Docker

Сборка образа:

```bash
docker build -t background-remover .