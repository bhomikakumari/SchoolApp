from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DB_NAME = "school_db"


client = AsyncIOMotorClient(MONGO_URL)
db = client[DB_NAME]
students_col = db["students"]
