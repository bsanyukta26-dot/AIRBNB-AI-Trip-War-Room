
import os
from dotenv import load_dotenv

# Load environment variables from backend/.env
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_FILE = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_FILE)


class Settings:
    PROJECT_NAME = "AI Trip War Room"
    API_VERSION = "1.0.0"

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///./trip_war_room.db"
    )

    JWT_SECRET = os.getenv(
        "JWT_SECRET",
        "change-this-secret-before-deployment"
    )

    JWT_ALGORITHM = "HS256"
    JWT_EXPIRE_MINUTES = int(
        os.getenv("JWT_EXPIRE_MINUTES", "60")
    )


settings = Settings()
