from fastapi import APIRouter, HTTPException
from passlib.context import CryptContext
from database import users
from models import UserRegister, UserLogin

router = APIRouter()

# Password Hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# -----------------------------
# Register API
# -----------------------------
@router.post("/register")
def register(user: UserRegister):

    # Check if email already exists
    existing_user = users.find_one({"email": user.email})

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Hash password
    hashed_password = pwd_context.hash(user.password)

    user_data = {
        "full_name": user.full_name,
        "email": user.email,
        "mobile": user.mobile,
        "address": user.address,
        "password": hashed_password
    }

    users.insert_one(user_data)

    return {
        "message": "User Registered Successfully"
    }


# -----------------------------
# Login API
# -----------------------------
@router.post("/login")
def login(user: UserLogin):

    db_user = users.find_one({"email": user.email})

    if db_user is None:
        raise HTTPException(status_code=404, detail="User Not Found")

    if not pwd_context.verify(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid Password")

    return {
        "message": "Login Successful",
        "user": {
            "name": db_user["full_name"],
            "email": db_user["email"]
        }
    }