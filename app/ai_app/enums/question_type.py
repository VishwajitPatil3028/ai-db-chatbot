from enum import Enum


class QuestionType(str, Enum):
    DATABASE = "DATABASE"

    DOCUMENT = "DOCUMENT"

    GENERAL = "GENERAL"