from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder,
)

from app.ai_app.prompts.sql.system_rules import SYSTEM_RULES
from app.ai_app.prompts.sql.security_rules import SECURITY_RULES
from app.ai_app.prompts.sql.examples import EXAMPLES


SYSTEM_PROMPT = f"""
{SYSTEM_RULES}

{SECURITY_RULES}

Examples:

{EXAMPLES}
"""


sql_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            SYSTEM_PROMPT,
        ),

        MessagesPlaceholder(
            variable_name="history",
        ),

        (
            "human",
            "{question}",
        ),
    ]
)