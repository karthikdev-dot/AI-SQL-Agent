from App.repository import sql_repository
from App.service import langchain_service
from App.database import get_database_schema


def get_database_data():

    query = "SELECT DATABASE() AS database_name"

    return sql_repository.execute_query(query)


def ask_question(prompt: str):

    # Step 1: Retrieve database schema dynamically
    schema = get_database_schema()

    # Step 2: Generate SQL using question and schema
    sql_query = langchain_service.generate_sql(
        user_question=prompt,
        schema=schema
    )

    print("\n========== GENERATED SQL ==========")
    print(repr(sql_query))
    print("===================================")

    # Step 3: Execute generated SQL
    result = sql_repository.execute_query(sql_query)

    # Step 4: Return response
    return {
        "question": prompt,
        "sql": sql_query,
        "result": result
    }