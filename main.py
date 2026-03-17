import logging

from fastapi import FastAPI

from app.api.routers.AdopterRouter import router as adopter_router
from app.api.routers.AdoptionRequestRouter import router as adoption_request_router
from app.api.routers.CatRouter import router as cat_router
from app.domain.AdoptionRequest import AdoptionRequest  
from app.domain.Adopter import Adopter  
from app.domain.Cat import Cat  
from app.infrastructure.database import create_db_and_tables


logging.basicConfig(
    filename="app.log",
    encoding="utf-8",
    filemode="a",
    level=logging.INFO,
    format="{asctime} - {levelname} - {message}",
    style="{",
    datefmt="%Y-%m-%d %H:%M",
)
logger = logging.getLogger("taiga-cat-shelter")

app = FastAPI()
app.include_router(cat_router)
app.include_router(adopter_router)
app.include_router(adoption_request_router)


@app.on_event("startup")
def on_startup():
    logger.info("Starting up application and creating database tables")
    create_db_and_tables()
