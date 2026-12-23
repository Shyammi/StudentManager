
from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Calculator API",
    description="Simple Calculator using FastAPI",
    version="1.0"
)

@app.get("/")
def home():
    return {"message": "Welcome to Calculator API"}

@app.get("/add")
def add(a: float, b: float):
    return {
        "operation": "addition",
        "result": a + b
    }

@app.get("/subtract")
def subtract(a: float, b: float):
    return {
        "operation": "subtraction",
        "result": a - b
    }

@app.get("/multiply")
def multiply(a: float, b: float):
    return {
        "operation": "multiplication",
        "result": a * b
    }

@app.get("/divide")
def divide(a: float, b: float):

    if b == 0:
        raise HTTPException(
            status_code=400,
            detail="Cannot divide by zero"
        )

    return {
        "operation": "division",
        "result": a / b
    }
