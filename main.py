from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from db import SessionLocal, engine, Base
import crud
import schemas

# 테이블 생성
Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/register")
def register(data: schemas.Register, db: Session = Depends(get_db)):
    user = crud.get_user(db, data.user_id)
    if user:
        return {"success": False, "message": "이미 존재하는 유저"}
    crud.create_user(db, data.user_id, data.password)
    return {"success": True, "message": "회원가입 성공"}

@app.post("/login")
def login(data: schemas.Login, db: Session = Depends(get_db)):
    user = crud.get_user(db, data.user_id)
    if not user:
        return {"message": "유저 없음"}
    if not crud.verify_user(user, data.password):
        return {"message": "비밀번호 틀림"}
    return {"success": True,"user_id": user.user_id, "message": "로그인 성공"}

@app.post("/session/start")
def session_start(data: schemas.SessionStart):
    return {"message": f"{data.user_id} 세션 시작됨"}

@app.post("/bpm")
def receive_bpm(data: schemas.BPM):
    print(f"[BPM] {data.user_id}: {data.bpm}")
    return {"message": "ok"}

@app.post("/session/end")
def session_end(data: schemas.SessionEnd, db: Session = Depends(get_db)):
    crud.add_record(db, data.user_id, data.distance, data.highHR, data.lowHR)
    return {"message": "세션 저장 완료"}

@app.get("/leaderboard")
def leaderboard(db: Session = Depends(get_db)):
    rows = crud.get_leaderboard(db)
    return [
        {
            "user_id": r.user_id,
            "distance": r.distance,
            "highHR": r.highHR,
            "lowHR": r.lowHR,
        }
        for r in rows
    ]

@app.get("/myrecords/{user_id}")
def get_my_records(user_id: str, db: Session = Depends(get_db)):
    rows = crud.get_records_by_user(db, user_id)
    return [
        {
            "record_id": r.record_id,
            "distance": r.distance,
            "highHR": r.highHR,
            "lowHR": r.lowHR,
        }
        for r in rows]

import uvicorn

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
    
