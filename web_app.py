from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ValidationError

from crews.fast_consultancy_crew import run_fast_consultancy_pipeline
from models.business_case import BusinessCase
from services.report_service import save_report
from utils.logger import configure_logging, get_logger


configure_logging()
logger = get_logger(__name__)

app = FastAPI(
    title="AI Market Intelligence Consultancy System",
    description="Web interface for a multi-agent AI consultancy report generator.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")


class ConsultancyRequest(BaseModel):
    company_name: str
    industry: str
    business_goal: str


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
            "Web analysis started for company=%s industry=%s",
            business_case.company_name,
            business_case.industry,
        )

        report = run_fast_consultancy_pipeline(business_case)
        report_path = save_report(business_case.company_name, report)

        return {
            "success": True,
            "report": report,
            "saved_path": str(report_path),
        }

    except ValidationError:
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": "Please provide a valid company name, industry, and business goal.",
            },
        )

    except Exception:
        logger.exception("Web consultancy pipeline failed")
        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "message": "The report could not be generated. Please check that your LLM server is running.",
            },
        )