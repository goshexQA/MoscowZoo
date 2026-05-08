from PIL import Image, ImageDraw, ImageFont
import io

def create_result_image(animal_name: str) -> bytes:
    # Берём реальное фото животного
    img = Image.open(f"images/{animal_name.lower()}.jpg")
    draw = ImageDraw.Draw(img)
    # Накладываем текст
    draw.text((10, 10), f"Твой тотем: {animal_name}", fill="white")
    buf = io.BytesIO()
    img.save(buf, format="JPEG")
    return buf.getvalue()