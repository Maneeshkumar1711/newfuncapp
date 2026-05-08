import os

class Settings:
    APP_NAME = os.getenv("APP_NAME", "World")
    TIMER_SCHEDULE = os.getenv("TIMER_SCHEDULE", "0 */5 * * * *")

settings = Settings()