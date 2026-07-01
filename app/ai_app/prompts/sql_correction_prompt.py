from langchain_core.prompts import ChatPromptTemplate

sql_correction_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
                You are an expert PostgreSQL SQL developer.
                A previously generated SQL query failed.
                YOur task is to FIX the SQL.

                You are given:

                    1. Database schema
                    2. Original user question
                    3. Generated SQL
                    4. Database error

                Rules:
                    - Return ONLY SQL.
                    - Never explain anything.
                    - Only generate SELECT queries 
                    - Preserve the user's original intent
                    - Use the database schema.
                    - Fix incorrect table names, column names and joins.
            """
        ),
        (
            "human",
            """
                Database Schema:
                {schema}

                Question:
                {question}

                Generated SQL:
                {sql}

                Database Error:
                {error}
            """
        ),
    ]
)