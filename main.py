from fastapi import FastAPI

app = FastAPI()

# items
items = []

@app.get("/")
def root():
    return {"Hello" : "World"}


@app.post("/items")
def create_item(item: str):
    items.append(item)
    return items