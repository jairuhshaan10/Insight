from pathlib import Path
from typing import Literal

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ValidationError

from crews.consultancy_crew import run_consultancy_pipeline
from crews.fast_consultancy_crew import run_fast_consultancy_pipeline
from models.business_case import BusinessCase
from services.pdf_service import generate_report_pdf
from services.report_service import save_report
from utils.logger import configure_logging, get_logger


configure_logging()
logger = get_logger(__name__)

app = FastAPI(
    title="Insight",
    description="Insight is an AI-powered market intelligence and consultancy report platform.",
    version="1.1.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")


class ConsultancyRequest(BaseModel):
    company_name: str
    industry: str
    business_goal: str
    analysis_mode: Literal["fast", "deep"] = "fast"


@app.get("/")
def home():
    return FileResponse("static/index.html")


@app.post("/api/analyse")
def analyse_business(request: ConsultancyRequest):
    try:
        business_case = BusinessCase(
            company_name=request.company_name,
            industry=request.industry,
            business_goal=request.business_goal,
        )

        logger.info(
            "Insight analysis started company=%s industry=%s mode=%s",
            business_case.company_name,
            business_case.industry,
            request.analysis_mode,
        )

        if request.analysis_mode == "deep":
            report = run_consultancy_pipeline(business_case)
        else:
            report = run_fast_consultancy_pipeline(business_case)

        markdown_path = save_report(
            f"{business_case.company_name}_{request.analysis_mode}",
            report,
        )

        pdf_path = generate_report_pdf(
            company_name=business_case.company_name,
            industry=business_case.industry,
            analysis_mode=request.analysis_mode,
            report_markdown=report,
        )

        return {
            "success": True,
            "mode": request.analysis_mode,
            "report": report,
            "saved_path": str(markdown_path),
            "pdf_path": str(pdf_path),
            "pdf_download_url": f"/api/download-pdf?path={pdf_path.as_posix()}",
        }

    except ValidationError:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": "Please provide a valid company name, industry, business goal, and analysis mode.",
            },
        )

    except Exception:
        logger.exception("Insight analysis failed")
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "message": "The report could not be generated. Please check that your LLM server is running.",
            },
        )


@app.get("/api/download-pdf")
def download_pdf(path: str):
    try:
        pdf_path = Path(path)

        if not pdf_path.exists():
            return JSONResponse(
                status_code=404,
                content={
                    "success": False,
                    "message": "PDF report was not found.",
                },
            )

        if pdf_path.suffix.lower() != ".pdf":
            return JSONResponse(
                status_code=400,
                content={
                    "success": False,
                    "message": "Invalid report file.",
                },
            )

        return FileResponse(
            path=str(pdf_path),
            media_type="application/pdf",
            filename=pdf_path.name,
        )

    except Exception:
        logger.exception("PDF download failed")
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "message": "The PDF could not be downloaded.",
            },
        )