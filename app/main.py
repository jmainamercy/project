from fastapi import FastAPI
from models import create_table
from routers import user,upload

app = FastAPI()
create_table()


