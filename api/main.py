from sqlalchemy import text
from core.database_connection import engine
from fastapi import FastAPI
from routes.auth.auth_routes import router as auth_router
from routes.profile.progress_photos_route import router as progress_photo_router
from routes.profile.user_measurements_route import router as user_measurements_router
from routes.profile.user_profile_route import router as user_profile_router
from routes.profile.user_weight_route import router as user_weight_router
from routes.planning.planning_routes import router as planning_router
from routes.tracker.tracker_routes import router as tracker_router

app = FastAPI(title="Personal Trainer API")


@app.get("/")
def root():
    return {"message": "Welcome to the Personal Trainer API"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/connection/check")
def check_connection():

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
        return {"status": "Database connection successful"}
    except Exception as e:
        return {"status": "Database connection failed", "error": str(e)}

app.include_router(auth_router, prefix="/auth", tags=["Authentication"])
app.include_router(progress_photo_router, prefix='/profile', tags=['Profile'])
app.include_router(user_measurements_router, prefix='/profile', tags=['Profile'])
app.include_router(user_profile_router, prefix='/profile', tags=['Profile'])
app.include_router(user_weight_router, prefix='/profile', tags=['Profile'])
app.include_router(planning_router, prefix='/planning', tags=['Planning'])
app.include_router(tracker_router, prefix='/tracker', tags=['Tracker'])
