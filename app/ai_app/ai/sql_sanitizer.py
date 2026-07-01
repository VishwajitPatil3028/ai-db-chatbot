import re


class SQLSanitizer:

    def sanitize(self, sql: str) -> str:
        sql = sql.strip()

        # Remove markdown
        sql = re.sub(r"```sql", "", sql, flags=re.IGNORECASE)
        sql = re.sub(r"```", "", sql)

        # Remove extra whitespace
        sql = re.sub(r"\s+", " ", sql)

        return sql.strip()


sql_sanitizer = SQLSanitizer()