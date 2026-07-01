from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """
    Incoming request from the client.
    """

    session_id: str = Field(
        ...,
        description="Unique session ID for conversation memory",
        examples=["user_123"],
    )

    question: str = Field(
        ...,
        description="User's natural language question",
        examples=["Show all customers from Pune"],
    )


class ChatResponse(BaseModel):
    """
    Response returned by the chatbot.
    """

    question: str

    answer: str

    data: list[dict]

    generated_sql: str | None = None
