# Inkwell website

A Django landing page for Inkwell Publishers, Cyber Cafe and Graphic Design.

The site includes a selected-work gallery at `/work/` and a testimonials page at
`/testimonials/`. The gallery uses the project images supplied for the site.
The testimonials page intentionally contains no sample customer quotes; add
approved customer feedback when it is available.

## Open in VS Code

From Command Prompt:

```cmd
cd /d C:\Users\PC\Desktop\inkwell_django
code .
```

## Run from Command Prompt

```cmd
cd /d C:\Users\PC\Desktop\inkwell_django
.venv\Scripts\activate.bat
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser. Press `Ctrl+C` in Command Prompt to stop the server.

## Run from PowerShell

```powershell
.\.venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py runserver
```

The checked-in settings use a local-only development key. Set `DJANGO_SECRET_KEY`
to a unique secret in the environment when deploying this project.

To install dependencies in a new environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
