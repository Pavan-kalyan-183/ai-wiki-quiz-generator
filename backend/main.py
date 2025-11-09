import os
from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.orm import Session
import json

from dotenv import load_dotenv
from database import Base, engine, get_db
from models import Quiz
from scraper import scrape_wikipedia
from llm_quiz_generator import generate_quiz

# Load environment variables
load_dotenv()

# Create tables if not exist
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Wiki Quiz Generator", version="1.0.0")

# Allow frontend access
origins = [
    "http://localhost:5173",
    "http://localhost:3000",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------- Request and Response Schemas ----------
class GenerateQuizRequest(BaseModel):
    url: str

class HistoryResponse(BaseModel):
    id: int
    url: str
    title: str
    date_generated: str

# --------- Routes ----------

@app.post("/generate_quiz")
def generate_quiz_from_url(payload: GenerateQuizRequest, db: Session = Depends(get_db)):
    try:
        title, text = scrape_wikipedia(payload.url)
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error scraping Wikipedia: {e}")

    try:
        quiz_data = generate_quiz(title, text)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating quiz: {e}")

    # Save to database
    record = Quiz(
        url=payload.url,
        title=title,
        scraped_content=text,
        full_quiz_data=json.dumps(quiz_data, indent=2)
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return {"title": title, "quiz_data": quiz_data}

@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    quizzes = db.query(Quiz).order_by(Quiz.id.desc()).all()
    return [
        {
            "id": q.id,
            "url": q.url,
            "title": q.title,
            "date_generated": q.date_generated.isoformat() if q.date_generated else "",
        }
        for q in quizzes
    ]

@app.get("/quiz/{quiz_id}")
def get_quiz(quiz_id: int, db: Session = Depends(get_db)):
    quiz = db.query(Quiz).filter(Quiz.id == quiz_id).first()
    if not quiz:
        raise HTTPException(status_code=404, detail="Quiz not found")

    return json.loads(quiz.full_quiz_data)
