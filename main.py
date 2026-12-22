from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/")
def get_random_number():
    return {"number": random.randint(1, 100)}