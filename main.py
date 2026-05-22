from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()
# data structure to hold items in memory

@app.get("/")
def read_root():
    return {"message": "Hello World"}
class Tea(BaseModel):
    id: int
    name: str
    description: str
teas: List[Tea] = []
# endpoint to create a new tea decoredor
@app.post("/teas/")
def create_tea(tea: Tea):
    teas.append(tea)
    return tea

@app.get("/teas/")
def get_teas():
    return teas

@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):
    for i, tea in enumerate(teas):
        if tea.id == tea_id:
            teas[i] = updated_tea
            return updated_tea
    return {"error": "Tea not found"}

@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for i, tea in enumerate(teas):
        if tea.id == tea_id:
            del teas[i]
            return {"message": "Tea deleted"}
    return {"error": "Tea not found"}