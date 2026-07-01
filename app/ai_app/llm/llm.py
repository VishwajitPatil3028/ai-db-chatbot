from langchain_openai import ChatOpenAI

from app.ai_app.config import settings

llm = ChatOpenAI(
    model=settings.MODEL_NAME,
    api_key=settings.OPENAI_API_KEY,
    temperature=0,
    max_retries=3,
    timeout=60,
)
