from pydantic import BaseModel, EmailStr
from typing import Optional

# ----------------------------
# User Registration Model
# ----------------------------
class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    mobile: str
    address: str
    password: str

# ----------------------------
# User Login Model
# ----------------------------
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# ----------------------------
# Complaint Model
# ----------------------------
class Complaint(BaseModel):
    title: str
    category: str
    location: str
    description: str
    priority: str
    image: Optional[str] = None

# ----------------------------
# Complaint Status Update
# ----------------------------
class ComplaintStatus(BaseModel):
    complaint_id: str
    status: str

# ----------------------------
# Contact Form Model
# ----------------------------
class Contact(BaseModel):
    name: str
    email: EmailStr
    subject: str
    message: str