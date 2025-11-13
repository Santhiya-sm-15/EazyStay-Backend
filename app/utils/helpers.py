import os
from typing import Optional
from fastapi import HTTPException, UploadFile
from app.utils.github_storage import github_storage

async def upload_image_to_github(file: UploadFile, folder: str, filename: str) -> Optional[str]:
    #Upload image to GitHub and return URL.
    try:
        content = await file.read()
        ext = os.path.splitext(file.filename)[1].lower()
        if ext not in {".jpg", ".jpeg", ".png",".jfif",".svg"}:
            raise HTTPException(status_code=400, detail="Invalid file type. Only JPEG, JPG, PNG are allowed")
    
        if len(content)>2*1024*1024:
            raise HTTPException(status_code=400,detail="File size exceeded. File size should be within 2MB")
        
        url = github_storage.upload_image(content, filename, folder)
        return url
    except Exception as e:
        print(f"Error uploading image: {e}")
        return None