from pydantic import ValidationError

from crews.consultancy_crew import run_consultancy_pipeline
from models.business_case import BusinessCase
from services.report_service import display_report, save_report
from services.validation_service import collect_business_case
from utils.logger import configure_logging, get_logger


def main() -> None:
    configure_logging()
    logger = get_logger(__name__)

    print("\nAI Market Intelligence Consultancy System")
    print("Type 'exit', 'quit', or 'q' at any prompt to leave.\n")

    while True:
        try:
            raw_case = collect_business_case()
            business_case = BusinessCase(**raw_case)

            logger.info(
                "Starting consultancy analysis for company=%s industry=%s",
                business_case.company_name,
                business_case.industry,
            )

            report = run_consultancy_pipeline(business_case)
            report_path = save_report(business_case.company_name, report)

            display_report(report)
            print(f"\nReport saved to: {report_path}\n")

            again = input("Run another analysis? (y/n): ").strip().lower()
            if again not in {"y", "yes"}:
                print("Goodbye.")
                break

        except KeyboardInterrupt:
            print("\nGoodbye.")
            break

        except ValidationError as exc:
            logger.warning("Input validation failed: %s", exc)
            print("Please check your inputs and try again.\n")

        except Exception:
            logger.exception("Consultancy pipeline failed")
            print(
                "The analysis could not be completed. "
                "Please check that Ollama or your configured LLM provider is running. "
                "Technical details were saved in logs/app.log.\n"
            )


if __name__ == "__main__":
    main()  