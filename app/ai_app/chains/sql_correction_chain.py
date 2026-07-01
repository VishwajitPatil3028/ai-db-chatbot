from langchain_core.output_parsers import StrOutputParser

from app.ai_app.ai.schema_reader import schema_reader
from app.ai_app.llm.llm import llm
from app.ai_app.prompts.sql_correction_prompt import (
    sql_correction_prompt,
)


class SQLCorrectionChain:

    def __init__(self):

        self.chain = sql_correction_prompt | llm | StrOutputParser()

    async def correct_sql(
        self,
        question: str,
        sql: str,
        error: str,
    ) -> str:

        schema = await schema_reader.get_schema()

        corrected_sql = await self.chain.ainvoke(
            {
                "schema": schema,
                "question": question,
                "sql": sql,
                "error": error,
            }
        )

        return corrected_sql.strip()


sql_correction_chain = SQLCorrectionChain()
