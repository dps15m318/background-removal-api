from io import BytesIO

from PIL import Image
from rembg import new_session, remove

session = new_session()


def remove_background(image_bytes: bytes) -> bytes:
    input_image = Image.open(BytesIO(image_bytes)).convert("RGBA")

    output_image = remove(input_image, session=session)

    output_buffer = BytesIO()
    output_image.save(output_buffer, format="PNG")

    return output_buffer.getvalue()