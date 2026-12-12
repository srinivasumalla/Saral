from fastapi import FastAPI, BackgroundTasks, HTTPException, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pathlib import Path
import logging
import os

# -------------------------------
# Logging setup
# -------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -------------------------------
# FastAPI initialization
# -------------------------------
app = FastAPI(
    title="Saral AI - Academic Paper to Video API",
    description="Convert academic papers to presentation videos with Google OAuth and Bhashini translation",
    version="1.1.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# -------------------------------
# Import routes AFTER app definition
# -------------------------------
from app.routes import api_keys, papers, scripts, slides, media, images, auth
from app.auth.google_auth import get_current_user, get_current_user_optional
from app.routes.translate import router as translate_router

# -------------------------------
# Include Routers
# -------------------------------
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(api_keys.router, prefix="/api/keys", tags=["API Keys"])
app.include_router(papers.router, prefix="/api/papers", tags=["Papers"])
app.include_router(scripts.router, prefix="/api/scripts", tags=["Scripts"])
app.include_router(slides.router, prefix="/api/slides", tags=["Slides"])
app.include_router(media.router, prefix="/api/media", tags=["Media"])
app.include_router(images.router, prefix="/api/images", tags=["Images"])
app.include_router(translate_router, prefix="/api/translate", tags=["Translation"])  # Bhashini

# -------------------------------
# Temp directories
# -------------------------------
temp_dirs = [
    "temp/arxiv_sources", "temp/images", "temp/title_slides",
    "temp/videos", "temp/audio", "temp/latex_template",
    "temp/slides", "temp/scripts"
]
for d in temp_dirs:
    Path(d).mkdir(parents=True, exist_ok=True)

# -------------------------------
# CORS setup
# -------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://saral.democratiseresearch.in",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8000",
        "http://127.0.0.1:8000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------------------
# Middleware: Logging
# -------------------------------
@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"Incoming request: {request.method} {request.url}")
    response = await call_next(request)
    logger.info(f"Response status: {response.status_code}")
    return response

# -------------------------------
# Exception Handlers
# -------------------------------
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    logger.error(f"HTTPException {exc.status_code}: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail, "path": str(request.url.path)}
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    logger.error(f"ValidationError: {exc.errors()}")
    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors(), "path": str(request.url.path)}
    )

# -------------------------------
# Static files
# -------------------------------
app.mount("/static", StaticFiles(directory="temp"), name="static")

# -------------------------------
# Public endpoints
# -------------------------------
@app.get("/")
async def root():
    return {
        "message": "Saral AI - Paper to Video API with Bhashini Integration",
        "version": "1.1.0",
        "docs": "/docs",
        "health": "/health"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "api_version": "1.1.0"}

@app.get("/api/user/profile")
async def get_user_profile(current_user: dict = Depends(get_current_user)):
    return {"user": current_user}

# -------------------------------
# Bhashini API keys (add your keys here)
# -------------------------------
Bhashini_API_KEY = os.getenv("BHASHINI_API_KEY", "YOUR_API_KEY_HERE")
Bhashini_SECRET = os.getenv("BHASHINI_SECRET", "YOUR_SECRET_HERE")

# You can now pass these keys to your `bhashini_service` module
# Example in bhashini_service.py:
#   headers = {
#       "X-API-KEY": Bhashini_API_KEY,
#       "X-API-SECRET": Bhashini_SECRET
#   }

# -------------------------------
# Run server
# -------------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
