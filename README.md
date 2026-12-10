# Flask hosting trial

## Run locally
    python -m venv venv
    venv\Scripts\activate        # Windows  (macOS/Linux: source venv/bin/activate)
    pip install -r requirements.txt
    python app.py                # http://127.0.0.1:5000

## Deploy on Render (free)
- Push this folder to a GitHub repo
- Render > New > Web Service > pick the repo
- Build command:  pip install -r requirements.txt
- Start command:  gunicorn app:app
- Instance type:  Free

## Deploy on PythonAnywhere (free)
- Upload the files, create a virtualenv, pip install -r requirements.txt
- Web tab > Add a new web app > Manual configuration
- In the WSGI file: from app import app as application
