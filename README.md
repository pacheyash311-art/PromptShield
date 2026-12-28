# PromptShield: Prompt Injection Detection System for AI Agents

A web app that checks text for signs of prompt injection before an AI agent reads it.

## Features
- Risk score, verdict and reasons
- Dashboard with counts, last 50 checks and delete

## Folders
    backend/   app.py, config.py, routes/, services/, models/
    frontend/  index.html, pages/, css/, js/
    database/  schema.sql

## Run
    pip install -r requirements.txt
    python backend/app.py
Open http://127.0.0.1:5000

## API
- `POST /api/scan` with `{"text": "..."}`
- `GET /api/history`, `DELETE /api/history`
- `GET /api/stats`

## Limitations
This is a baseline that matches English patterns. Attacks can be worded to avoid it, and
"No rule matched" does not mean the text is safe. It has not been evaluated on a dataset.

## Next steps
Test on a labelled dataset and compare with an ML classifier.

## Test and evaluate
    pip install -r requirements-dev.txt
    pytest
    python evaluate.py
`data/samples.csv` is a tiny hand-written demo set. Do not report its numbers as research results.
