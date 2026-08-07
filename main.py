from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.responses import Response

from model import remove_background


app = FastAPI(
    title="Background Removal API",
    description="Веб-сервис для удаления фона с изображений",
    version="1.0.0",
)


@app.get("/")
async def root():
    """
    Проверка работоспособности сервера.
    """

    return {
        "message": "Background Removal API is running"
    }


@app.post("/predict")
async def predict(
    file: UploadFile = File(...)
):
    """
    Удаляет фон с загруженного изображения
    и возвращает PNG-файл.
    """

    # --------------------------------------------------
    # Проверяем формат файла
    # --------------------------------------------------

    allowed_types = {
        "image/jpeg",
        "image/png",
        "image/webp",
    }

    if file.content_type not in allowed_types:
        raise HTTPException(
            status_code=400,
            detail=(
                "Неподдерживаемый формат файла. "
                "Используйте JPG, JPEG, PNG или WEBP."
            ),
        )

    # --------------------------------------------------
    # Читаем изображение
    # --------------------------------------------------

    image_bytes = await file.read()

    if not image_bytes:
        raise HTTPException(
            status_code=400,
            detail="Загруженный файл пуст.",
        )

    # --------------------------------------------------
    # Удаляем фон
    # --------------------------------------------------

    try:
        result_bytes = remove_background(image_bytes)

    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        print(
            f"Ошибка при обработке изображения: {exc}"
        )

        raise HTTPException(
            status_code=500,
            detail=(
                "Произошла ошибка при удалении фона."
            ),
        ) from exc

    # --------------------------------------------------
    # Возвращаем PNG-файл
    # --------------------------------------------------

    return Response(
        content=result_bytes,
        media_type="image/png",
        headers={
            "Content-Disposition": (
                'attachment; '
                'filename="image_without_background.png"'
            )
        },
    )