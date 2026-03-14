# School Test Results App

**Stack:** Python (FastAPI) + React (Vite) + MongoDB

---

## Prerequisites

- Python 3.10+
- Node.js 18+
- MongoDB running locally on `mongodb://localhost:27017`

---

## Backend Setup

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

Backend runs at: http://localhost:8000

---

## Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: http://localhost:5173

---

## Features

- Add students with Full Name, Marks (1–100), Fee Paid (Yes/No)
- JS validation with alert popups for all required fields
- Pass/Fail logic:
  - Marks ≥ 60 + Fee Paid = Yes → **Pass** (green)
  - Marks ≥ 60 + Fee Paid = No → **"Pay fees to check result"**
  - Marks < 60 → **Fail** (red)
- Edit any record (loads back into form)
- Delete one or multiple records via checkboxes
- UI matches the provided HTML/CSS template exactly
