# 🔗 Snip.ly — URL Shortener

A clean, fast, deploy-ready URL shortener built with **Python Flask** and **SQLite**.

## Features

- ✂️ Shorten any URL to a 6-character code
- 🏷️ Optional custom aliases (e.g., `snip.ly/my-link`)
- 📊 Click tracking and analytics dashboard
- 📋 One-click copy to clipboard
- 📱 Fully responsive, mobile-friendly design
- 🚀 Ready to deploy on Render or Heroku

## Tech Stack

| Layer      | Technology                    |
|------------|-------------------------------|
| Backend    | Python 3.11, Flask 3.0        |
| Database   | SQLite + SQLAlchemy ORM       |
| Frontend   | HTML5, CSS3, Vanilla JS       |
| Deployment | Gunicorn, Render / Heroku     |

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/shafixd/Url-shortner.git
cd Url-shortner
```

### 2. Create a virtual environment and install dependencies

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Set environment variables (optional)

```bash
cp .env.example .env          # or create .env manually
# Set SECRET_KEY=your-secret-key
```

### 4. Run the app

```bash
python app.py
```

Visit [http://localhost:5000](http://localhost:5000)

## Usage

1. **Shorten a URL** — paste a long URL in the input box and click *Shorten URL*.
2. **Custom alias** — optionally type a custom alias (3–20 characters).
3. **Copy** — use the *Copy* button to copy the short link.
4. **Stats** — click *Stats* in the navbar to see all links and click counts.

## Deployment

### Render

1. Push the repo to GitHub.
2. Create a new **Web Service** on [Render](https://render.com).
3. Set **Build Command**: `pip install -r requirements.txt`
4. Set **Start Command**: `gunicorn app:app`
5. Add an environment variable `SECRET_KEY` with a strong random value.

Alternatively, use the included `render.yaml` for one-click deployment.

### Heroku

```bash
heroku create your-app-name
heroku config:set SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
git push heroku main
```

## Project Structure

```
Url-shortner/
├── app.py              # Flask application & routes
├── models.py           # SQLAlchemy database models
├── extensions.py       # Flask extensions (db)
├── config.py           # Configuration (env vars)
├── requirements.txt    # Python dependencies
├── Procfile            # Gunicorn start command
├── render.yaml         # Render deployment config
├── runtime.txt         # Python version pin
├── templates/
│   ├── base.html       # Base layout
│   ├── index.html      # Home page
│   ├── stats.html      # Analytics page
│   └── 404.html        # Custom 404
└── static/
    ├── css/style.css   # Responsive stylesheet
    └── js/script.js    # Copy & form validation
```

## License

MIT — see [LICENSE](LICENSE) for details.