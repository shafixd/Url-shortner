import random
import string

import validators
from flask import Flask, flash, redirect, render_template, request, url_for
from dotenv import load_dotenv

from config import Config
from extensions import db
from models import URL

load_dotenv()

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

with app.app_context():
    db.create_all()


def generate_short_code(length=6):
    """Generate a random alphanumeric short code."""
    chars = string.ascii_letters + string.digits
    while True:
        code = ''.join(random.choices(chars, k=length))
        if not URL.query.filter_by(short_code=code).first():
            return code


@app.route('/', methods=['GET', 'POST'])
def index():
    shortened_url = None

    if request.method == 'POST':
        original_url = request.form.get('original_url', '').strip()
        custom_alias = request.form.get('custom_alias', '').strip()

        # Validate URL
        if not original_url:
            flash('Please enter a URL.', 'error')
        elif not validators.url(original_url):
            flash('Please enter a valid URL (include http:// or https://).', 'error')
        else:
            # Determine short code
            if custom_alias:
                if len(custom_alias) < 3 or len(custom_alias) > 20:
                    flash('Custom alias must be between 3 and 20 characters.', 'error')
                    return render_template('index.html', shortened_url=None)

                if not custom_alias.isalnum() and not all(
                    c.isalnum() or c in '-_' for c in custom_alias
                ):
                    flash('Custom alias can only contain letters, numbers, hyphens, and underscores.', 'error')
                    return render_template('index.html', shortened_url=None)

                existing = URL.query.filter_by(short_code=custom_alias).first()
                if existing:
                    flash('That custom alias is already taken. Please choose another.', 'error')
                    return render_template('index.html', shortened_url=None)

                short_code = custom_alias
            else:
                # Check if the URL already has a short code
                existing = URL.query.filter_by(original_url=original_url).first()
                if existing:
                    shortened_url = request.host_url + existing.short_code
                    recent_urls = URL.query.order_by(URL.created_at.desc()).limit(5).all()
                    return render_template('index.html', shortened_url=shortened_url, recent_urls=recent_urls)

                short_code = generate_short_code()

            new_url = URL(original_url=original_url, short_code=short_code)
            db.session.add(new_url)
            db.session.commit()

            shortened_url = request.host_url + short_code

    recent_urls = URL.query.order_by(URL.created_at.desc()).limit(5).all()
    return render_template('index.html', shortened_url=shortened_url, recent_urls=recent_urls)


@app.route('/<short_code>')
def redirect_url(short_code):
    url_entry = URL.query.filter_by(short_code=short_code).first_or_404()
    url_entry.clicks += 1
    db.session.commit()
    return redirect(url_entry.original_url)


@app.route('/stats')
def stats():
    urls = URL.query.order_by(URL.created_at.desc()).all()
    return render_template('stats.html', urls=urls)


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=Config.DEBUG)
