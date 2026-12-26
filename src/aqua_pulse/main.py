
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from src.aqua_pulse.prediction_api import router as prediction_router
from src.aqua_pulse.ward_api import router as ward_router

app = FastAPI(
    title="AquaPulse AI",
    description="Water Shortage Prediction and Intelligence API",
    version="1.0.0"
)


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "error": "Invalid request parameters",
            "details": exc.errors()
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(
    request: Request,
    exc: Exception
):
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "error": "Internal server error"
        }
    )


@app.get("/")
def home():
    return {
        "project": "AquaPulse AI",
        "status": "Success"
    }


@app.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "api": "Operational"
    }


@app.get("/project-info")
def project_info():
    return {
        "project": "AquaPulse AI",
        "study_area": "Bhubaneswar, Odisha",
        "wards": 40,
        "dataset_records": 20000,
        "data_type": "Synthetic"
    }


app.include_router(prediction_router)
app.include_router(ward_router)
