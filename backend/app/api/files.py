import os
import time
from pathlib import Path
import uuid
import shutil
from click import File
from fastapi import APIRouter, UploadFile

from backend.app.common.exception import BusinessException
from app.config import ALLOWED_EXTENSIONS, BASE_DIR, MAX_FILE_SIZE, UPLOAD_DIR
from app.common.response import Response




router = APIRouter(prefix="/files", tags=["File Management"])

@router.post("/upload")
def upload(file : UploadFile=File(...)):
    if not file.filename:
        raise BusinessException(message="Filename can not be ")

    original_name = os.path.basename(file.filename)
    ext = Path(original_name).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise BusinessException(message=f"Unsupported file type: {ext}")
    if file.size and file.size > MAX_FILE_SIZE:
        raise BusinessException(message=f"File size must not exceed: {MAX_FILE_SIZE // 1024 // 1024}MB")

    disk_name = f"{int(time.time() * 1000)}_{uuid.uuid4().hex[:8]}{ext}"
    save_path = UPLOAD_DIR / disk_name

    with open(save_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return Response.success(
        data={
            "original_name": original_name,
            "disk_name": disk_name,
            "size": file.size,
            "url": f"/uploads/{disk_name}",
        })