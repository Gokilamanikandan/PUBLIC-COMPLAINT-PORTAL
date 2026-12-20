import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
DB_NAME = os.getenv("DB_NAME", "complaint_portal")

client = MongoClient(MONGO_URI)
db = client[DB_NAME]

users = db["users"]
complaints = db["complaints"]
