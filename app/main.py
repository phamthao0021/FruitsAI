from pathlib import Path
import shutil
import traceback
import uuid

from fastapi import FastAPI, File, Request, UploadFile
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.predictor import predict_image

# ======================================================
# FASTAPI
# ======================================================

app = FastAPI(
    title="AppleAI",
    version="3.0.0",
    description="YOLO11 Apple Detection System"
)

# ======================================================
# PATH
# ======================================================

BASE_DIR = Path(__file__).resolve().parent

STATIC_DIR = BASE_DIR / "static"
TEMPLATE_DIR = BASE_DIR / "templates"
UPLOAD_DIR = BASE_DIR / "uploads"

UPLOAD_DIR.mkdir(exist_ok=True)

print("=" * 60)
print("BASE_DIR      :", BASE_DIR)
print("STATIC_DIR    :", STATIC_DIR)
print("TEMPLATE_DIR  :", TEMPLATE_DIR)
print("UPLOAD_DIR    :", UPLOAD_DIR)
print("=" * 60)

print("Template Exists :", TEMPLATE_DIR.exists())
print("index.html      :", (TEMPLATE_DIR / "index.html").exists())

# ======================================================
# STATIC
# ======================================================

app.mount(
    "/static",
    StaticFiles(directory=str(STATIC_DIR)),
    name="static"
)

templates = Jinja2Templates(
    directory=str(TEMPLATE_DIR)
)

# ======================================================
# HOME
# ======================================================

@app.get("/")
async def home(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={}
    )

# ======================================================
# PREDICT
# ======================================================

@app.post("/api/predict")
async def predict(file: UploadFile = File(...)):

    filepath = None

    try:

        ext = Path(file.filename).suffix.lower()

        allow_ext = [
            ".jpg",
            ".jpeg",
            ".png",
            ".bmp",
            ".webp"
        ]

        if ext not in allow_ext:

            return JSONResponse(

                status_code=400,

                content={

                    "success": False,

                    "message": "Unsupported image format."

                }

            )

        filename = f"{uuid.uuid4().hex}{ext}"

        filepath = UPLOAD_DIR / filename

        with open(filepath, "wb") as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        result = predict_image(str(filepath))

        return JSONResponse(result)

    except Exception as e:

        traceback.print_exc()

        return JSONResponse(

            status_code=500,

            content={

                "success": False,

                "message": str(e)

            }

        )

    finally:

        if filepath and filepath.exists():

            filepath.unlink()

# ======================================================
# HEALTH
# ======================================================

@app.get("/api/health")
async def health():

    return {

        "status": "OK",

        "model": "YOLO11",

        "version": "3.0.0"

    }