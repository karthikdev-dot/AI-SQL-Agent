# AI SQL Agent 🤖

### Ask Questions in English. Get SQL Results Automatically.

## 1. Project Overview

AI SQL Agent is an AI-powered application that allows users to interact with a SQL database using natural language instead of writing SQL queries manually.

Users can ask questions in simple English, such as:

- Show all products.
- Find products with a price greater than 500.
- How many products are available?
- Show the products in descending order of price.

The AI understands the user's question, generates the corresponding SQL query, executes it against the database and displays the results through a user-friendly frontend.

The main goal of this project is to make database interaction easier, faster and accessible even for users who don't have strong SQL knowledge.

## 2. Problem Statement

Traditionally, interacting with a SQL database requires knowledge of SQL syntax.

For example, to retrieve products costing more than 500, a user needs to write:

```sql
SELECT * FROM products WHERE price > 500;
```

Users without SQL knowledge may find this difficult.

**Our Solution:**

AI SQL Agent allows users to simply ask:

"Show products costing more than 500."

The AI converts this natural-language question into an SQL query and retrieves the required information from the database.

## 3. Technologies Used

### Backend
- Python
- FastAPI
- LangChain
- Ollama
- SQLAlchemy

### Frontend
- React.js
- Vite
- JavaScript
- HTML
- CSS

### Database
- SQL Database

### Tools
- VS Code
- Postman
- Swagger UI
- Git & GitHub

## 4. System Architecture

The project follows a frontend-backend architecture.

```text
          USER
            |
            |
     React Frontend
            |
            | HTTP Request
            |
       FastAPI Backend
            |
            |
       LangChain
            |
            |
       Ollama (LLM)
            |
            |
   Natural Language
       to SQL
            |
            |
      SQLAlchemy
            |
            |
       SQL Database
            |
            |
      Query Results
            |
            |
       FastAPI
            |
            |
     React Frontend
            |
            |
      Display Results
```

## 5. How Does It Work?

The application follows these steps:

**Step 1: User Input**

The user enters a question in natural language through the React frontend.

Example:

"Show all products with a price greater than 500."

**Step 2: API Request**

The frontend sends the user's question to the FastAPI backend through an HTTP POST request.

**Step 3: AI Processing**

LangChain manages the interaction with the Ollama language model.

The language model understands the user's question and generates the corresponding SQL query.

**Step 4: Database Interaction**

SQLAlchemy is used to communicate with the database and execute the generated SQL query.

**Step 5: Query Validation**

The backend restricts query execution to SELECT statements and prevents multiple SQL statements from being executed together.

This helps prevent unauthorized database modifications.

**Step 6: Display Results**

The backend returns the query results to the frontend, where users can view the output.

## 6. Project Structure

```text
AI-SQL-Agent/
│
├── App/
│   ├── routes/
│   │   └── sql_routes.py
│   │
│   ├── service/
│   │   ├── sql_service.py
│   │   └── langchain_service.py
│   │
│   ├── repository/
│   │   └── sql_repository.py
│   │
│   ├── database.py
│   │
│   └── main.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 7. Backend API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks whether the application is running |
| GET | `/health` | Checks backend health |
| GET | `/database` | Retrieves database information |
| POST | `/ask` | Accepts a natural-language question and returns SQL results |

### Example API Request

**POST /ask**

Request Body:

```json
{
    "prompt": "Show all products"
}
```

The backend processes the question and returns the generated SQL query and its results.

## 8. Key Features

- Natural Language to SQL Conversion.
- AI-powered SQL Query Generation.
- Integration with Ollama for local LLM execution.
- LangChain for managing LLM interactions.
- FastAPI REST API integration.
- SQLAlchemy database connectivity.
- Query execution and result retrieval.
- SELECT-only query execution for database safety.
- React-based user interface.
- Backend and frontend integration.

## 9. Advantages

1. **No Manual SQL Writing:** Users can interact with databases using simple English.
2. **Easy Database Access:** Makes database querying easier for non-technical users.
3. **AI Integration:** Uses Large Language Models to understand natural-language questions.
4. **Local LLM Execution:** Ollama allows running supported language models locally.
5. **Improved Productivity:** Reduces the effort required to write SQL queries manually.
6. **Modular Architecture:** Separates routing, business logic and database operations.

## 10. How to Run the Project

### Prerequisites

- Python installed.
- Node.js and npm installed.
- Ollama installed.
- A supported Ollama model downloaded.
- SQL database configured.

### Step 1: Clone the Repository

```bash
git clone https://github.com/karthikdev-dot/AI-SQL-Agent.git
```

```bash
cd AI-SQL-Agent
```

### Step 2: Set Up Backend

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure the database connection and Ollama model settings according to your local configuration.

### Step 3: Start Ollama

Start Ollama and ensure your configured model is available.

For example:

```bash
ollama list
```

### Step 4: Run FastAPI Backend

```bash
uvicorn App.main:app --reload
```

Backend runs at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### Step 5: Run React Frontend

Open another terminal:

```bash
cd frontend
```

Install frontend dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the frontend URL displayed in your terminal.

## 11. Future Enhancements

- Support for more complex SQL queries.
- Better query validation and security.
- Database schema-aware query generation.
- Support for multiple database systems.
- Query history and saved queries.
- Data visualization using charts and graphs.
- Improved error handling and query explanations.

## 12. Conclusion

AI SQL Agent demonstrates how Artificial Intelligence and Large Language Models can simplify traditional database interactions.

By combining FastAPI, LangChain, Ollama, SQLAlchemy and React, this project provides a natural-language interface for querying SQL databases.

It demonstrates practical implementation of Generative AI, LLM integration, REST APIs, database connectivity and full-stack application development.

---

## Author

**Karthik**

GitHub: https://github.com/karthikdev-dot

Project Repository: https://github.com/karthikdev-dot/AI-SQL-Agent
