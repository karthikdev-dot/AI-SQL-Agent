
from App.database import engine
from sqlalchemy import text
import sqlglot
from sqlglot import exp


ALLOWED_TABLES = {"products"}


def validate_query(query: str):

    # 1. Parse SQL using MySQL dialect
    try:
        statements = [
            statement
            for statement in sqlglot.parse(query, read="mysql")
            if statement is not None
        ]

    except sqlglot.errors.ParseError:
        raise ValueError("Invalid SQL syntax")

    # 2. Allow only one SQL statement
    if len(statements) != 1:
        raise ValueError("Multiple SQL statements are not allowed")

    statement = statements[0]

    # 3. Allow only SELECT statements
    if not isinstance(statement, exp.Select):
        raise ValueError("Only SELECT queries are allowed")

    # 4. Block SELECT INTO operations
    if any(isinstance(node, exp.Into) for node in statement.walk()):
        raise ValueError("SELECT INTO operations are not allowed")

    # 5. Restrict table access
    tables = statement.find_all(exp.Table)

    for table in tables:

        table_name = table.name.lower()

        if table_name not in ALLOWED_TABLES:
            raise ValueError(
                f"Access to table '{table_name}' is not allowed"
            )

        if table.db or table.catalog:
            raise ValueError("Database-qualified table access is not allowed")

    return True


def execute_query(query: str):

    # Validate SQL before execution
    validate_query(query)

    with engine.connect() as connection:

        result = connection.execute(text(query))

        columns = result.keys()

        rows = [
            dict(zip(columns, row))
            for row in result.fetchall()
        ]

        return rows
