
from fastapi import APIRouter, UploadFile, File, HTTPException
from PIL import Image
import io
import os

router = APIRouter()

INPUT_DIR = "input"
os.makedirs(INPUT_DIR, exist_ok=True)

@router.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):

    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException( status_code=400, detail="Only JPG and PNG images are supported")

    contents = await file.read()

    if len(contents) > 10 * 1024 * 1024:
        raise HTTPException( status_code=413, detail="Image must be smaller than 10 MB")

    try:
        image = Image.open(io.BytesIO(contents)).convert("RGB")
    except Exception:
        raise HTTPException( status_code=400, detail="Invalid image file")

    image.save(os.path.join(INPUT_DIR, "input_image.png"))

    return {
        "message": "Image uploaded successfully",
        "filename": file.filename,
        "width": image.width,
        "height": image.height
    }
