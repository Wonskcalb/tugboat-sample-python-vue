# tugboat-sample-python-vue

Notes app: a Vue 3 frontend (`frontend/`, Vite) and a Flask API (`backend/`) on PostgreSQL.
Run the API on port 8081 so the Vite dev and preview proxies find it.
- Backend: `cd backend && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt && DATABASE_URL=postgres://postgres:test@localhost:5432/postgres PORT=8081 .venv/bin/gunicorn --bind 0.0.0.0:$PORT main:app` (psycopg2 needs libpq headers to build)
- Frontend dev: `cd frontend && npm install && npm run dev` (open the printed URL)
- Frontend production: `cd frontend && npm install && npm run build && npm start` (PORT defaults to 8080)
