from pydantic import BaseModel

class Register(BaseModel):
    user_id: str
    password: str

class Login(BaseModel):
    user_id: str
    password: str

class SessionStart(BaseModel):
    user_id: str

class BPM(BaseModel):
    user_id: str
    bpm: str

class SessionEnd(BaseModel):
    user_id: str
    distance: str
    highHR: str
    lowHR: str

class LeaderboardResponse(BaseModel):
    user_id: str
    distance: str
    highHR: str
    lowHR: str
