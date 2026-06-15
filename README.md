# Sentiment Analyzer Django App

A small Django REST API that analyzes sentiment using TextBlob.

The app also includes a simple HTML frontend at `/` that submits text to the API and shows the sentiment live.

## Endpoint

`POST /api/sentiment/`

## Frontend

Open `/` in a browser, enter text, and click Analyze.

Request body:

```json
{
  "text": "I love this app"
}
```

Response:

```json
{
  "text": "I love this app",
  "sentiment": "positive",
  "polarity": 0.5,
  "subjectivity": 0.6
}
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
