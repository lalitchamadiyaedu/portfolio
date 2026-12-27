# Lalit Chamadiya | Django portfolio

## First start

Use Python 3.12 or 3.13 on your computer. Extract the entire ZIP to a writable private directory. The first start needs internet access to install Python packages.

- Windows users can double-click **Start-Windows.bat** or run `py -3 setup_local.py` in this directory.
- On macOS or Linux use `python3 setup_local.py`. Your Python installation needs the venv module.

Choose **1** for the prepared Neon database. In [Neon](https://console.neon.tech/), open **neon-violet-brush**, click **Connect**, choose the default branch and **lalit_portfolio**, and copy the PostgreSQL connection string. Paste the URI alone into the launcher, without the psql command, quotes or variable name. The input stays hidden. Avoid choosing neondb, which belongs to a different application. The selected database shares the project's compute and storage allowances.

Choose **2** for an independent SQLite demo. It includes the same initial content. Changes in one database do not sync to the other. The launcher creates a private .env in your folder and reuses it on subsequent starts. To switch databases, stop the server and move that file to a private backup location before starting again.

When prompted, choose a username, email and strong password. There is no default admin password. Keep the terminal running and visit [the portfolio](http://127.0.0.1:8000/) and [Django admin](http://127.0.0.1:8000/admin/) on the same computer. Use Ctrl+C to stop. Start the same way next time.

## Edit your portfolio

| Admin area | How to use it |
| --- | --- |
| Projects | Click Add, enter title, description and technologies. Add an optional short keyboard label, image, live link, GitHub link and example code with output. Check Published and save. |
| Skills | Add a title and optional proficiency from 0 to 100. Visitors see these under About → Skills & education. |
| Education and Certificates | Enter qualifications, dates and institutions. Certificate files or verification links are optional. |
| Profiles | Edit the existing name, role, intro, biography, contact details, social URLs, photo and PDF resume. |
| Messages | Read contact form submissions and mark them read. No email forwarding is configured. |

The dashboard counts published projects, published skills and unread messages. Lower position values appear first. Uncheck Published to hide content. Reload the Django homepage after saving. The Projects menu lists all published projects. Keys 2–4 switch to the current group of three projects as you scroll. Keys 1, 5 and 6 always open Home, About and Contact.

Uploads are limited to 5 MB each. Files are saved under uploads/ on the machine running Django. Keep a backup of both uploads and your database. The initial profile photo is bundled. Example code and sample output are displayed as text and are never executed. Only post material you want visible to visitors.

## Hosting

The included Django application is separate from the static preview. No DNS or hosting has changed. Local admin updates apply to this Django app. To make the admin available online, deploy this folder to a Python or Docker host with persistent disk storage.

1. Set DEBUG=0, a new random SECRET_KEY, DATABASE_URL for lalit_portfolio with sslmode=require, ALLOWED_HOSTS as a comma-separated list of hostnames and CSRF_TRUSTED_ORIGINS as the matching https origins. Generate a key with `python -c "import secrets; print(secrets.token_urlsafe(64))"`. Keep .env, credentials and uploads out of Git.
2. Configure HTTPS. Set TRUST_PROXY=1 only behind a trusted reverse proxy that overwrites X-Forwarded-Proto and blocks direct access. Keep the upload directory private and writable. The included Dockerfile expects a persistent volume at /app/uploads writable by the studio user. Copy any local uploads when moving the app.
3. The Dockerfile collects static files, migrates on startup and runs Gunicorn. For a non-Docker host, install requirements.txt, run `python manage.py collectstatic --noinput` and `python manage.py migrate`, then start `gunicorn config.wsgi:application`. Use `python manage.py createsuperuser` only if the selected database has no admin yet.
4. Run `python manage.py check --deploy`. HSTS subdomains and preload are intentionally unset until the domain owner verifies HTTPS coverage. Configure rate limits at the host for admin login and messages. The included contact throttle is per process. Verify the site and admin on the new host before changing your domain.

## Testing

Run `python manage.py test` in an activated virtual environment with DEBUG=1 and DATABASE_URL unset using a fresh working copy. To test PostgreSQL use a disposable local database with permission to create a test database. Do not use a live database for tests.
