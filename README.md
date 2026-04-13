# AI Mock Interview System

An AI-powered simulation tool that evaluates interview scenarios using NLP to provide instant scoring and feedback.

## Features
- **Intent Classification:** Understands whether a candidate's response is technical, behavioral, or a clarification.
- **Response Scoring:** Evaluates candidate answers against a curated set of expected keywords.
- **REST API:** Features a Flask-based REST API reducing user evaluation cycles.

## Setup
1. Create a virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the application:
   ```bash
   python app.py
   ```
3. Test the API:
   ```bash
   curl -X POST -H "Content-Type: application/json" -d "{\"response\":\"I used Python and some database optimization for the backend.\"}" http://127.0.0.1:5000/api/analyze_response
   ```
