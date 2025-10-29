# Minimal Django test

This folder contains a minimal script to verify a working Django installation.

Files added:

- `django_test.py` — small script that imports Django, configures minimal settings, and runs `django.setup()`.
- `requirements.txt` — lists Django (for convenience).

Quick steps for Windows PowerShell (from the project folder):

```powershell
# 1. Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the test
python django_test.py
```

If the script prints the Django version and "django.setup() completed successfully.", your Django environment is correctly configured for basic usage.

Notes:

- The script is intentionally minimal and does not create a full Django project or run a server.
- If you want a full project scaffold, tell me and I can create one (settings, manage.py, app, etc.).
