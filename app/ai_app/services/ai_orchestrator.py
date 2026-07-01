from sqlalchemy.ext.asyncio import AsyncSession

from app.ai_app.config import settings

from app.ai_app.ai.sql_executor import sql_executor
from app.ai_app.ai.sql_validator import sql_validator

from app.ai_app.chains.classifier_chain import (
    classifier_chain,
)
from app.ai_app.chains.response_chain import (
    response_chain,
)
from app.ai_app.chains.sql_chain import (
    sql_chain,
)
from app.ai_app.chains.sql_correction_chain import (
    sql_correction_chain,
)

from app.ai_app.enums.question_type import (
    QuestionType,
)


class AIOrchestrator:

    MAX_SQL_RETRIES = 2

    async def process(
        self,
        session_id: str,
        question: str,
        db: AsyncSession,
    ) -> dict:

        # ----------------------------------------
        # Step 1 : Classify User Question
        # ----------------------------------------

        question_type = await classifier_chain.classify(question)

        print("=" * 70)
        print("Question :", question)
        print("Question Type :", question_type)
        print("=" * 70)

        # ----------------------------------------
        # DATABASE QUESTIONS
        # ----------------------------------------

        if question_type == QuestionType.DATABASE:

            return await self._handle_database_question(
                session_id=session_id,
                question=question,
                db=db,
            )

        # ----------------------------------------
        # DOCUMENT QUESTIONS
        # ----------------------------------------

        elif question_type == QuestionType.DOCUMENT:

            return {
                "question": question,
                "answer": "Document RAG pipeline will be implemented in Phase 4.",
                "data": [],
            }

        # ----------------------------------------
        # GENERAL QUESTIONS
        # ----------------------------------------

        return {
            "question": question,
            "answer": "General chat will be implemented in a later phase.",
            "data": [],
        }

    # ===========================================================
    # DATABASE PIPELINE
    # ===========================================================

    async def _handle_database_question(
        self,
        session_id: str,
        question: str,
        db: AsyncSession,
    ) -> dict:

        # -----------------------------
        # Generate SQL
        # -----------------------------

        generated_sql = await sql_chain.generate_sql(
            question=question,
            session_id=session_id,
        )

        try:
            generated_sql = sql_validator.validate(generated_sql)

        except Exception:

            return {
                "question": question,
                "answer": (
                    "I can only answer questions by reading data from the database. "
                    "For security reasons, I cannot insert, update, delete, drop, "
                    "or modify database records."
                ),
                "data": [],
                "generated_sql": generated_sql if settings.DEBUG else None,
            }

        result = None

        # -----------------------------
        # Execute SQL
        # -----------------------------

        for attempt in range(self.MAX_SQL_RETRIES + 1):

            try:

                result = await sql_executor.execute(
                    db=db,
                    sql=generated_sql,
                )

                break

            except Exception as e:

                print(f"\nSQL Execution Failed (Attempt {attempt + 1})")

                print(str(e))

                if attempt == self.MAX_SQL_RETRIES:

                    raise Exception(
                        f"Failed after "
                        f"{self.MAX_SQL_RETRIES + 1} attempts.\n\n"
                        f"{str(e)}"
                    )

                # --------------------------------
                # SQL Self Correction
                # --------------------------------

                generated_sql = await sql_correction_chain.correct_sql(
                    question=question,
                    sql=generated_sql,
                    error=str(e),
                )

                generated_sql = sql_validator.validate(generated_sql)

                print("\nCorrected SQL\n")
                print(generated_sql)

        # -----------------------------
        # Generate Natural Language Response
        # -----------------------------

        answer = await response_chain.generate_response(
            question=question,
            result=result,
        )

        response = {
            "question": question,
            "answer": answer,
            "data": result,
        }

        if settings.DEBUG:
            response["generated_sql"] = generated_sql

        return response


ai_orchestrator = AIOrchestrator()
