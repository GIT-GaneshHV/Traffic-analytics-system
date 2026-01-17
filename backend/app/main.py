from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from backend.app.api.routes import router

app = FastAPI(
    title="AI-Powered City Traffic Analytics",
    version="1.0"
)

# API routes
app.include_router(router)

# Serve frontend at /ui (NOT /)
app.mount("/ui", StaticFiles(directory="frontend", html=True), name="frontend")
