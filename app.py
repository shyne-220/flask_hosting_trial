import os
import platform
from datetime import datetime, timezone

from flask import Flask, jsonify, redirect, render_template, request, url_for

app = Flask(__name__)

# In-memory list: proves POST requests work on the host.
# It resets whenever the app restarts or sleeps. Use a real database for real data.
messages = []


@app.route("/")
def home():
    return render_template(
        "index.html",
        messages=messages,
        server_time=datetime.now(timezone.utc).strftime("%d %b %Y, %H:%M:%S UTC"),
        python_version=platform.python_version(),
        host=request.host,
    )


@app.route("/message", methods=["POST"])
def add_message():
    name = request.form.get("name", "").strip()[:40] or "Anonymous"
    text = request.form.get("text", "").strip()[:200]
    if text:
        messages.insert(0, {
            "name": name,
            "text": text,
            "time": datetime.now(timezone.utc).strftime("%H:%M UTC"),
        })
        del messages[20:]  # keep only the latest 20
    return redirect(url_for("home"))


@app.route("/health")
def health():
    return jsonify(status="ok", time=datetime.now(timezone.utc).isoformat())


if __name__ == "__main__":
    # Local development only. In production, gunicorn runs the app.
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
