## Ouidah Reads

A React and Django application for browsing books and creating loans.
Video Link: https://drive.google.com/file/d/1FNchCRXvfCEar_ygdofzGOoaHqGU0ELk/view?usp=drive_link

## Prerequisites

- Python 3.12 or newer
- Node.js and npm

## Run the backend

Open a terminal in the project root, then run:

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install django django-cors-headers
py manage.py migrate
py manage.py runserver
```

The Django API is available at `http://127.0.0.1:8000/`. You can access:

- `http://127.0.0.1:8000/api/books/`
- `http://127.0.0.1:8000/api/books/available/`
- `http://127.0.0.1:8000/api/loans/`

Keep this terminal running while using the frontend.

## Run the frontend

Open a second terminal in the project root, then run:

```powershell
cd frontend
npm install
npm run dev -- --port 5174
```

Open `http://localhost:5174/` in your browser.

The frontend port is set to `5174` because the Django settings allow requests from `http://localhost:5174`.