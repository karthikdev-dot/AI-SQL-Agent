import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, inspect

# Load .env file
load_dotenv(
    dotenv_path=os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        ".env"
    )
)

# Database configuration
database_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

# Create database engine
engine = create_engine(
    database_url,
    pool_pre_ping=True
)


# Retrieve all accessible user databases and their tables
def get_database_schema():

    inspector = inspect(engine)

    schema = {}

    # System databases to exclude
    excluded_databases = {
        "information_schema",
        "mysql",
        "performance_schema",
        "sys"
    }

    # Get all accessible databases
    databases = inspector.get_schema_names()

    for database in databases:

        if database.lower() in excluded_databases:
            continue

        schema[database] = {}

        # Get all tables inside each database
        tables = inspector.get_table_names(schema=database)

        for table in tables:

            columns = inspector.get_columns(
                table,
                schema=database
            )

            schema[database][table] = []

            for column in columns:

                schema[database][table].append({
                    "column_name": column["name"],
                    "data_type": str(column["type"])
                })

    return schema