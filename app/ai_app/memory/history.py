from langchain_community.chat_message_histories import ChatMessageHistory

# In-memory session storage
# Later we can replace this with Redis or PostgreSQL
_store: dict[str, ChatMessageHistory] = {}


def get_session_history(session_id: str) -> ChatMessageHistory:
    """
    Returns the chat history for a session.
    Creates a new history if it doesn't exist.
    """

    if session_id not in _store:
        _store[session_id] = ChatMessageHistory()

    return _store[session_id]


def clear_session_history(session_id: str) -> None:
    """
    Clears a single session's conversation history.
    """

    if session_id in _store:
        del _store[session_id]


def clear_all_history() -> None:
    """
    Clears all conversation history.
    """

    _store.clear()
