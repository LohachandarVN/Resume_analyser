# Resume Analyzer — Keyword-Based Prototype

A local full-stack educational application that compares resume text with job requirements and stores analysis history.

## Features
- Responsive HTML/CSS interface, JavaScript form handling and sample input.
- Case-insensitive matching against a fixed skill vocabulary; matched and missing skills.
- Match percentage = matched required skills / recognized required skills × 100.
- SQLite history of scores and skill names; raw resume and job text are not stored.
- Input validation, parameterized SQL inserts and automated tests.

## Requirements and setup
Python 3.10+ and a web browser. No pip packages or API keys required.

Open this folder in VS Code and run:

```powershell
python --version
python app.py
```

Open http://127.0.0.1:8000 in your browser. Click **Load sample**, then **Analyze resume**. Expected result: 60%, matched CSS, HTML, Java; missing JavaScript and SQL. Refresh the page or restart the server to see persisted history. Press Ctrl+C in the terminal to stop.

## Architecture
Browser (HTML/CSS/JS) → HTTP POST /api/analyze → Python keyword matching → SQLite INSERT → JSON response. GET /api/history retrieves saved results using SELECT.

## Files
- `app.py`: HTTP server, matching algorithm, validation and database functions.
- `schema.sql`: table definition, primary key and score constraint.
- `static/index.html`: form and result structure.
- `static/style.css`: responsive layout and styling.
- `static/script.js`: fetch requests and DOM updates.
- `tests/test_app.py`: matching and persistence tests.
- `.gitignore`: excludes local database and Python cache.

## SQL practice
The application uses CREATE TABLE, INSERT, SELECT, ORDER BY, LIMIT, primary keys and CHECK constraints. To inspect the database after an analysis, run `python -c "import sqlite3; print(sqlite3.connect('history.db').execute('SELECT * FROM history').fetchall())"`.

## Tests
From the project root run `python -m unittest discover -s tests -v`. Tests cover matching, missing skills, token boundaries, no recognized requirements and database persistence.

## Limitations
This is keyword matching, not AI, semantic matching, or a validated ATS score. Paste plain text; PDF uploads are not supported. The fixed vocabulary cannot recognize every skill. The server is for local learning, not public production deployment. Use fictional data for demonstrations.

## Learning and attribution
AI-assisted starter implementation. Review the source, run the tests, and add your own modifications. Describe your personal contributions accurately and check any application rules before submitting as skill evidence.

Suggested independent extension: add a skill to the vocabulary, add a corresponding test, then implement a SQL average-score report.

## GitHub upload
Create an empty repository named `resume-analyzer`, then run `git init`, `git add .`, `git status`, `git commit -m "Add resume analyzer"`, `git branch -M main`, `git remote add origin YOUR_REPOSITORY_URL`, and `git push -u origin main`. Replace the URL with your repository URL. Check that history.db is not staged.
