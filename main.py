from fastapi import FastAPI
from schemas import BallInput
import input

app = FastAPI(
    title="Innings Summary API",
    version="1.0.0"
)

@app.post("/ball_summary")
def ball_summary(ball: BallInput):

    input.update_match_summary(ball)

    return {
        "message": "Ball added successfully"
    }

@app.get("/innings_summary")
def innings_summary():
    return input.get_innings_summary()

@app.get("/")
def home():
    return {
        "message": "Innings Summary API is live"
    }