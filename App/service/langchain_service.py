from langchain_ollama import ChatOllama
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


# 1. Connect to Qwen through Ollama
llm = ChatOllama(
    model="qwen2.5:3b",
    temperature=0
)


# 2. Create dynamic SQL prompt
sql_prompt = PromptTemplate(
    input_variables=["user_question", "database_schema"],
    template="""
You are an expert MySQL query generator.

Your task is to convert the user's question into a valid MySQL SELECT query.

DATABASE SCHEMA:
{database_schema}

RULES:
1. Generate only SELECT queries.
2. Never generate INSERT, UPDATE, DELETE, DROP, ALTER or TRUNCATE.
3. Use only tables and columns available in the provided schema.
4. Use correct MySQL syntax.
5. Do not invent table names or column names.
6. Return only the SQL query.
7. Do not include markdown or explanations.
8. If the question cannot be answered using the provided schema,
   do not invent a query.

USER QUESTION:
{user_question}

SQL QUERY:
"""
)


# 3. Create output parser
parser = StrOutputParser()


# 4. Create LangChain pipeline using LCEL
chain = sql_prompt | llm | parser


# 5. Generate SQL dynamically
def generate_sql(user_question: str, schema: dict):

    response = chain.invoke({
        "user_question": user_question,
        "database_schema": str(schema)
    })

    response = response.strip()

    # Remove Markdown code fences
    if response.startswith("```sql"):
        response = response[len("```sql"):]

    elif response.startswith("```"):
        response = response[len("```"):]

    if response.endswith("```"):
        response = response[:-3]

    return response.strip()