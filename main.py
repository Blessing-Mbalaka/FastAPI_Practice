import fastapi
import uvicorn
import random


#putting the code in a function to avoid running it when imported; it gives
#us control to when we want to make it.
app = fastapi.FastAPI()

@app.get("/")
async def root():
    return {"example": "Hello World", 'data':0}



@app.get("/random")
async def get_random():
    rn: int = random.randint(0, 100)
    return {'number': rn, 'limit': 100}

@app.get("/random/{limit}")
async def get_random_limit(limit: int):
    rn: int = random.randint(0, limit)
    return {'number': rn, 'limit': limit}