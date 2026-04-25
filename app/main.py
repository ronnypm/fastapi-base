from fastapi import FastAPI
from app.core.settings import get_settings
settings = get_settings()


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=settings.app_description,
    contact={
        "name": "R",
        "email": "R"
    }
)


@app.get("/", tags=["system"])
async def root() -> dict:
    return {
        "message": f"{settings.message}"
    }
