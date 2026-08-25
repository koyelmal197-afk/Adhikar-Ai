from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "Adhikar AI Backend",
        "rag_ready": True,
        "supported_acts": [
            "Right to Information Act, 2005",
            "Consumer Protection Act, 2019",
            "Model Tenancy Act, 2021",
            "Code on Wages, 2019"
        ]
    }
