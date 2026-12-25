# Student Skill Agent

A luxury, minimal agent that helps students explore their interests, find a skill, and learn it free.

## What it does

1. Asks what the student loves, their goal, and daily study time.
2. Suggests skills that fit their interests.
3. Builds a simple step-by-step learning path.
4. Links to free YouTube searches and free course providers (freeCodeCamp, Coursera, edX, Khan Academy).
5. Lets students ask doubts in simple English.
6. Gives a short quiz.
7. Unlocks a downloadable project certificate after a ₹99 Razorpay payment.

> Payment is in test/demo mode in this first version. No real money moves until a Razorpay account/KYC is connected safely with server-side verification. Never commit API keys or secrets.

> The certificate is a project completion certificate from this app, not an accredited university qualification.

## Run locally (Windows)

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000

## Deploy on Render

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`

Or use the included `render.yaml`.

## Environment variables

Copy `.env.example` values into your hosting provider's environment settings. Never put real secrets in code or GitHub.
