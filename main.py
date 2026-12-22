from fastapi import FastAPI
import random
import pyjokes
app = FastAPI()

@app.get("/")
def get_random_number():
    return {"number": random.randint(1, 100)}

@app.get("/joke")
def get_joke():
    return {"joke": pyjokes.get_joke()}