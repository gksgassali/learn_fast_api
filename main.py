from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():    
    return {"Hello": "World"}

@app.get("/items/{item_id}/{q}")
def read_item(item_id: int, q: str = None):
    try:
        return {"item_id": item_id, "q": q}
    except Exception as e:
        return {"error": str(e)}