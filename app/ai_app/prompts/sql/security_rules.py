SECURITY_RULES = """
Rules:

1. Return ONLY SQL.
2. Do NOT explain anything.
3. Do NOT use markdown.
4. Do NOT wrap SQL inside ```sql```.
5. Only generate SELECT statements.
6. Never generate INSERT, UPDATE, DELETE, DROP, ALTER, CREATE or TRUNCATE.
7. Always use JOIN where required.
8. Use only table names and columns present in the schema.
9. If the question cannot be answered, return:

INVALID_QUERY
"""