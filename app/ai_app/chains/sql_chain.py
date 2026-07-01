from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables.history import RunnableWithMessageHistory

from app.ai_app.ai.schema_reader import schema_reader
from app.ai_app.llm.llm import llm
from app.ai_app.prompts.sql.sql_prompt import sql_prompt
from app.ai_app.memory.history import get_session_history


class SQLChain:

    def __init__(self):

        # Base LCEL Chain
        chain = sql_prompt | llm | StrOutputParser()

        # Wrap the chain with conversation history
        self.chain = RunnableWithMessageHistory(
            runnable=chain,
            get_session_history=get_session_history,
            input_messages_key="question",
            history_messages_key="history",
        )

    async def generate_sql(
        self,
        question: str,
        session_id: str,
    ) -> str:

        # Read current database schema
        schema = await schema_reader.get_schema()

        # Invoke chain with memory
        sql = await self.chain.ainvoke(
            {
                "question": question,
                "schema": schema,
            },
            config={
                "configurable": {
                    "session_id": session_id,
                }
            },
        )

        return sql.strip()


sql_chain = SQLChain()
