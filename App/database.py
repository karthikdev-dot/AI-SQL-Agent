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


# Dynamic Database Schema Retrieval
def get_database_schema():

    inspector = inspect(engine)

    schema = {}

    # Retrieve all table names
    tables = inspector.get_table_names()

    for table in tables:

        # Retrieve columns for each table
        columns = inspector.get_columns(table)

        schema[table] = []

        for column in columns:

            schema[table].append({
                "column_name": column["name"],
                "data_type": str(column["type"])
            })

    return schema