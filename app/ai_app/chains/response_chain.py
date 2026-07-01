from langchain_core.output_parsers import StrOutputParser

from app.ai_app.llm.llm import llm
from app.ai_app.prompts.response_prompt import response_prompt


class ResponseChain:

    def __init__(self):

        self.chain = response_prompt | llm | StrOutputParser()

    async def generate_response(
        self,
        question: str,
        result,
    ) -> str:

        return await self.chain.ainvoke(
            {
                "question": question,
                "result": result,
            }
        )


response_chain = ResponseChain()
