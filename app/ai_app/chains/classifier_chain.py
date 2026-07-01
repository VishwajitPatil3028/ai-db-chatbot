from langchain_core.output_parsers import StrOutputParser

from app.ai_app.enums.question_type import QuestionType

from app.ai_app.llm.llm import llm

from app.ai_app.prompts.classifier_prompt import (
    classifier_prompt,
)


class ClassifierChain:

    def __init__(self):

        self.chain = (
            classifier_prompt
            | llm
            | StrOutputParser()
        )

    async def classify(
        self,
        question: str,
    ) -> QuestionType:

        result = await self.chain.ainvoke(
            {
                "question": question,
            }
        )

        result = result.strip().upper()

        if result == "DATABASE":
            return QuestionType.DATABASE

        elif result == "DOCUMENT":
            return QuestionType.DOCUMENT

        return QuestionType.GENERAL


classifier_chain = ClassifierChain()