from App.database import engine
from sqlalchemy import text, inspect
import sqlglot
from sqlglot import exp


# 1. Dynamically discover all accessible databases and tables
def get_allowed_tables():

    inspector = inspect(engine)

    allowed_tables = {}

    excluded_databases = {
        "information_schema",
        "mysql",
        "performance_schema",
        "sys"
    }

    databases = inspector.get_schema_names()

    for database in databases:

        if database.lower() in excluded_databases:
            continue

        tables = inspector.get_table_names(schema=database)

        allowed_tables[database.lower()] = {
            table.lower() for table in tables
        }

    return allowed_tables


# 2. Validate SQL query
def validate_query(query: str):

    try:

        statements = [
            statement
            for statement in sqlglot.parse(query, read="mysql")
            if statement is not None
        ]

    except sqlglot.errors.ParseError:

        raise ValueError("Invalid SQL syntax")

    # Allow only one SQL statement
    if len(statements) != 1:

        raise ValueError("Multiple SQL statements are not allowed")

    statement = statements[0]

    # Allow only SELECT
    if not isinstance(statement, exp.Select):

        raise ValueError("Only SELECT queries are allowed")

    # Block SELECT INTO
    if any(isinstance(node, exp.Into) for node in statement.walk()):

        raise ValueError("SELECT INTO operations are not allowed")

    # Get all accessible databases and tables
    allowed_tables = get_allowed_tables()

    default_database = engine.url.database.lower()

    # Collect CTE names so they are not mistaken for physical tables
    cte_names = {
        cte.alias_or_name.lower()
        for cte in statement.find_all(exp.CTE)
    }

    # Check every table used in the query
    for table in statement.find_all(exp.Table):

        table_name = table.name.lower()

        # Skip CTE references
        if table_name in cte_names and not table.db:
            continue

        # Block three-part database-qualified access
        if table.catalog:
            raise ValueError(
                "Catalog-qualified table access is not allowed"
            )

        # If database is specified
        if table.db:

            database_name = table.db.lower()

            if database_name not in allowed_tables:

                raise ValueError(
                    f"Database '{database_name}' is not allowed"
                )

            if table_name not in allowed_tables[database_name]:

                raise ValueError(
                    f"Table '{table_name}' does not exist "
                    f"in database '{database_name}'"
                )

        else:

            # Find databases containing this table
            matching_databases = [
                database
                for database, tables in allowed_tables.items()
                if table_name in tables
            ]

            if not matching_databases:

                raise ValueError(
                    f"Table '{table_name}' does not exist"
                )

            # Prefer the default database if it contains the table
            if default_database in matching_databases:

                selected_database = default_database

            elif len(matching_databases) == 1:

                selected_database = matching_databases[0]

            else:

                raise ValueError(
                    f"Table '{table_name}' exists in multiple databases. "
                    "Please specify the database name."
                )

            # Automatically qualify the table
            table.set(
                "db",
                exp.to_identifier(selected_database, quoted=True)
            )

    # Return normalized SQL with database names
    return statement.sql(dialect="mysql")


# 3. Execute SQL query
def execute_query(query: str):

    # Validate and normalize query
    validated_query = validate_query(query)

    with engine.connect() as connection:

        result = connection.execute(text(validated_query))

        rows = result.mappings().all()

        return [dict(row) for row in rows]
