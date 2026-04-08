from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models
from passlib.context import CryptContext
from jose import jwt
from pydantic import BaseModel

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SECRET_KEY = "secret"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class SignupRequest(BaseModel):
    username: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str


def hash_password(password):
    return pwd_context.hash(password)

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

def create_token(data: dict):
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

@app.post("/signup")
def signup(data: SignupRequest, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.username == data.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    user = models.User(
        username=data.username,
        password=hash_password(data.password),
        role="admin"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {"message": "User created"}

@app.post("/login")
def login(data: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == data.username).first()

    if not user:
        raise HTTPException(status_code=400, detail="User not found")

    if not verify_password(data.password, user.password):
        raise HTTPException(status_code=400, detail="Wrong password")

    token = create_token({"user_id": user.id})

    return {
        "access_token": token,
        "user_id": user.id
    }

class SlotRequest(BaseModel):
    category: str
    day: int
    start: str
    end: str

@app.get("/slots")
def get_slots(week: int = Query(1), db: Session = Depends(get_db)):
    return db.query(models.Slot).all()

@app.post("/slots")
def add_slot(data: SlotRequest, db: Session = Depends(get_db)):
    slot = models.Slot(
        category=data.category,
        day=data.day,
        start=data.start,
        end=data.end,
        booked=False,
        user_id=None
    )
    db.add(slot)
    db.commit()
    db.refresh(slot)
    return slot

@app.post("/book/{slot_id}")
def book_slot(slot_id: int, user_id: int, db: Session = Depends(get_db)):
    slot = db.query(models.Slot).filter(models.Slot.id == slot_id).first()

    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")

    if slot.booked:
        raise HTTPException(status_code=400, detail="Already booked")

    slot.booked = True
    slot.user_id = user_id
    db.commit()

    return {"message": "Booked"}

@app.post("/unbook/{slot_id}")
def unbook_slot(slot_id: int, user_id: int, db: Session = Depends(get_db)):
    slot = db.query(models.Slot).filter(models.Slot.id == slot_id).first()

    if not slot:
        raise HTTPException(status_code=404, detail="Slot not found")

    slot.booked = False
    slot.user_id = None
    db.commit()

    return {"message": "Cancelled"}
@app.on_event("startup")
def create_default_user():
    db = SessionLocal()

    existing = db.query(models.User).filter(models.User.username == "admin").first()

    if not existing:
        user = models.User(
            username="admin",
            password=hash_password("admin"),
            role="admin"
        )
        db.add(user)
        db.commit()

    db.close()