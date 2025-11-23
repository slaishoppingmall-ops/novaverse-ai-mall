from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
import base64

from services import style_rules, style_engine, vision_tasks
from services.tryon import simple_overlay   # ← this is the key line


router = APIRouter(prefix="/style", tags=["style"])


