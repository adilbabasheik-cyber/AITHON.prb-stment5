# AI-Powered Code Learning and Debugging Assistant

## Overview
This project is an intelligent programming education platform that assists students in learning and debugging code. It provides code analysis, automated error detection, programming exercise generation, and interactive tutorials.

## Features
- Code analysis and explanation
- Automated error detection and debugging suggestions
- Programming exercise generation based on difficulty levels
- Interactive tutorials with step-by-step guidance

## Technology Stack
- Backend: FastAPI (Python)
- Frontend: Simple HTML/JavaScript interface
- API communication via REST endpoints

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js and npm (optional, if extending frontend)

### Backend Setup
1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the backend server:
   ```bash
   uvicorn main:app --reload
   ```

### Frontend Setup
- Open `index.html` in a web browser.
- Ensure the backend server is running at `http://localhost:8000`.

## Usage
- Use the web interface to input code for analysis and error detection.
- Generate programming exercises by selecting difficulty.
- Access interactive tutorials with step-by-step guidance.

## Future Improvements
- Implement real code analysis and debugging logic.
- Enhance frontend with React or other frameworks.
- Add user authentication and progress tracking.
- Support multiple programming languages.

## License
MIT License
