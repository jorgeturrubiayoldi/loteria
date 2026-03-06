from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class TeamStats(BaseModel):
    team_name: str
    position: int
    points: int
    form: List[str]  # e.g., ["W", "D", "L", "W", "W"]
    wins: int
    draws: int
    losses: int
    goals_for: int
    goals_against: int

class Match(BaseModel):
    id: str  # Unique ID for the match
    home_team: str
    away_team: str
    date: datetime
    round: int
    status: str  # "SCHEDULED", "LIVE", "FINISHED"
    probability_home: float
    probability_draw: float
    probability_away: float
    curious_fact: Optional[str] = None

class Prediction(BaseModel):
    match_id: str
    selection: List[str]  # ["1"], ["X"], ["2"], ["1", "X"] (double), etc.

class QuinielaWeek(BaseModel):
    week_number: int
    matches: List[Match]
    deadline: datetime
