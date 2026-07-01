from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db

from app.schemas.chat import (
    ChatRequest,
    ChatResponse,
)

from app.ai_app.services.chat_service import chat_service

router = APIRouter()


@router.post(
    "/",
    response_model=ChatResponse,
    status_code=status.HTTP_200_OK,
)
async def chat(
    request: ChatRequest,
    db: AsyncSession = Depends(get_db),
):
    """
    Chat with the AI Database Assistant.
    """

    try:

        response = await chat_service.chat(
            session_id=request.session_id,
            question=request.question,
            db=db,
        )

        return response

    except Exception as e:

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e),
        )
