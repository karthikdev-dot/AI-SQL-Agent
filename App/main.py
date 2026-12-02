from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from App.routes import sql_routes

app = FastAPI(
    title="AI SQL Agent",
    description="Ask questions in English and get SQL results",
    version="1.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(sql_routes.router)


@app.get("/")
def home():
    return {"message": "AI SQL Agent is running"}
