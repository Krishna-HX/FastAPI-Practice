from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {
        "msg" : "FastAPI backend is running"
    }

@app.get("/login")
def login():
    return {"message": "Login successful"}