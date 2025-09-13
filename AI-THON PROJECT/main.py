from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(title="AI-Powered Code Learning and Debugging Assistant")

class CodeRequest(BaseModel):
    code: str
    language: Optional[str] = "python"

class ExerciseRequest(BaseModel):
    difficulty: str  # e.g. "easy", "medium", "hard"

class TutorialStep(BaseModel):
    step_number: int
    instruction: str
    code_snippet: Optional[str] = None

@app.post("/analyze_code")
async def analyze_code(request: CodeRequest):
    # Placeholder for code analysis and explanation
    explanation = f"Analyzing code in {request.language}..."
    # TODO: Implement real analysis
    return {"explanation": explanation}

@app.post("/detect_errors")
async def detect_errors(request: CodeRequest):
    # Placeholder for error detection and debugging suggestions
    errors = []
    suggestions = []
    # TODO: Implement real error detection
    return {"errors": errors, "suggestions": suggestions}

@app.post("/generate_exercise")
async def generate_exercise(request: ExerciseRequest):
    # Placeholder for exercise generation based on difficulty
    exercises = {
        "easy": "Write a function to add two numbers.",
        "medium": "Write a function to check if a string is a palindrome.",
        "hard": "Implement a basic calculator supporting +, -, *, / operations."
    }
    exercise = exercises.get(request.difficulty.lower(), "No exercise available for this difficulty.")
    return {"exercise": exercise}

@app.get("/tutorial")
async def get_tutorial():
    # Placeholder for interactive tutorial steps
    tutorial_steps = [
        {"step_number": 1, "instruction": "Understand the problem statement."},
        {"step_number": 2, "instruction": "Write the initial code."},
        {"step_number": 3, "instruction": "Test the code with sample inputs."},
        {"step_number": 4, "instruction": "Debug errors if any."},
        {"step_number": 5, "instruction": "Optimize and refactor the code."}
    ]
    return {"tutorial": tutorial_steps}
