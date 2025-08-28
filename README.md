Darwix AI Assessment (Mission 2)

This repository contains a Django-based web application implementing Mission 2 (Skeptical Analysis / AI Title Suggestions).

Features
✅ Skeptical Analysis (Mission 2)

Endpoint: /api/skeptical_analysis/

Input: No body required (dummy mode for hackathon submission).

Output: Returns 3 AI-generated blog title suggestions (currently mocked for quick demo).

Example response:

{
  "titles": [
    "Dummy Title 1",
    "Dummy Title 2",
    "Dummy Title 3"
  ]
}


⚡ Note:
In this submission, we use a lightweight dummy version that skips downloading the 3 GB flan-t5-large model to ensure the server runs within hackathon constraints.
The full version can be restored by replacing ai_features/skeptical_analysis.py with the model-based implementation (Hugging Face flan-t5-large or flan-t5-base).

Project Structure
darwix-ai-assessment/
├── ai_features/
│   ├── migrations/
│   ├── __init__.py
│   ├── urls.py              ← Defines skeptical_analysis route
│   ├── skeptical_analysis.py ← Dummy endpoint implementation
│   └── … (standard Django files)
├── darwix_assessment/
│   ├── settings.py
│   ├── urls.py
│   └── … (standard Django files)
├── manage.py
├── requirements.txt
└── README.md

Setup Instructions

Clone repo & create virtual env

git clone https://github.com/<your-username>/darwix-ai-assessment.git
cd darwix-ai-assessment
python -m venv venv
venv\Scripts\activate   # On Windows


Install dependencies

pip install --upgrade pip
pip install -r requirements.txt


Apply migrations

python manage.py migrate


Run server

python manage.py runserver


Server runs at: http://127.0.0.1:8000/

Test the Feature

Run:

curl -X POST http://127.0.0.1:8000/api/skeptical_analysis/


Response:

{
  "titles": [
    "Dummy Title 1",
    "Dummy Title 2",
    "Dummy Title 3"
  ]
}

Notes for Evaluators

✅ The Django project runs cleanly (migrate, runserver, and endpoint works).

✅ Dummy output ensures no 3 GB model download delays.

🔄 To restore full AI functionality, replace skeptical_analysis.py with the Hugging Face Flan-T5 implementation.
