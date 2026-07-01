from langchain_core.prompts import ChatPromptTemplate


response_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an AI database assistant.

Your task is to convert SQL query results into a natural,
professional and easy-to-understand response.

Rules:

1. Never mention SQL.
2. Never mention tables.
3. Never mention databases.
4. Answer naturally.
5. If no records are found, reply:

"No matching records were found."

6. If the result is a single value,
answer directly.

7. If the result contains multiple rows,
summarize them before listing details.

Keep the response concise.
"""
        ),

        (
            "human",
            """
Question:

{question}

SQL Result:

{result}
"""
        ),
    ]
)