from fastapi import FastAPI
import os 

from dotenv import load_dotenv
load_dotenv()


app = FastAPI()

@app.get("/")
async def index():
    return {"message": os.getenv("a")}