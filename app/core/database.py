from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from motor.motor_asyncio import AsyncIOMotorClient
from app.core.config import settings

# postgres connection
engine = create_engine(settings.postgres_url)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# mongodb connection
client = AsyncIOMotorClient(settings.mongo_url)
database = client["hotel_db"]

home_collection = database.get_collection("home")
about_collection = database.get_collection("about")
gallery_collection = database.get_collection("gallery")
facility_collection = database.get_collection("facilities")
contact_collection = database.get_collection("contact")
terms_and_conditions_collection = database.get_collection("terms_and_conditions")
cancellation_policies_collection = database.get_collection("cancellation_policies")
log_collection = database.get_collection("eazystay_logs")