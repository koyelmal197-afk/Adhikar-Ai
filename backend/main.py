from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.config import settings
from backend.routes import health, rights, rti

app = FastAPI(
    title="ADHIKAR AI — Citizen Rights & RTI Backend",
    description="AI-Powered Indian Citizen Rights & RTI Assistance API grounded in Indian Statutes",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount Routes
app.include_router(health.router, prefix="/api", tags=["Health"])
app.include_router(rights.router, prefix="/api/rights", tags=["Rights Navigator"])
app.include_router(rti.router, prefix="/api/rti", tags=["RTI Generator"])

@app.get("/")
def read_root():
    return {
        "status": "online",
        "app": "ADHIKAR AI",
        "tagline": "Understand Your Rights. Take the Right Action.",
        "docs_url": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main.py:app", host="0.0.0.0", port=8000, reload=True)
