# AyuRelief — Personalized Ayurvedic Remedies Platform

A full-stack Django web application that helps users discover their Ayurvedic **Dosha** constitution (Vata, Pitta, Kapha) and search for natural remedies by condition, symptom, or remedy name.

## Features
- **Authentication:** Secure registration (with strong password generator & eye visibility toggles), login, logout, and activity logging.
- **Interactive Dosha Test:** 5-question constitution quiz with an animated SVG donut chart, percentage breakdown, and ability to retake/update results.
- **Ayurvedic Remedies Search:** Search across diseases, symptoms, and natural remedies with curated ingredients and preparation instructions.
- **Contact & Feedback:** Contact form saved to the database + email notification, and authenticated user feedback ratings.
- **Responsive UI:** Modern frosted-glass aesthetic with smooth pop-up animations and full mobile support.

## Tech Stack
- **Backend:** Python 3.11, Django 5.2
- **Database:** SQLite (`db.sqlite3`)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript, Inline SVG
- **Deployment:** Vercel (`@vercel/python` + WhiteNoise)

## Run Locally
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open `http://127.0.0.1:8000/`.
