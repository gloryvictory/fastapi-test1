from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import engine
from .models import Base
from .routers import area_router, org_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FastAPI Test Project",
    description="API для работы с таблицами r_area и r_org в схеме gsx2test",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(area_router)
app.include_router(org_router)


@app.get("/")
def read_root():
    return {"message": "FastAPI Test Project is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}