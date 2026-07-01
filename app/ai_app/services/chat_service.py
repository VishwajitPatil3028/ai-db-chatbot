from sqlalchemy.ext.asyncio import AsyncSession

from app.ai_app.services.ai_orchestrator import (
    ai_orchestrator,
)


class ChatService:

    async def chat(
        self,
        session_id: str,
        question: str,
        db: AsyncSession,
    ):

        return await ai_orchestrator.process(
            session_id=session_id,
            question=question,
            db=db,
        )


chat_service = ChatService()
