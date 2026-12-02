
from fastapi import APIRouter,HTTPException
from pydantic import BaseModel
from App.service import sql_service

router = APIRouter()


class PromptRequest(BaseModel):
    prompt: str


@router.get("/health")
def health_check():
    return {"status": "SQL Agent is healthy"}


@router.get("/database")
def get_database():
    return sql_service.get_database_data()


@router.post("/ask")
def ask_question(request: PromptRequest):

    try:
        response = sql_service.ask_question(request.prompt)
        return response

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing your request"
        )