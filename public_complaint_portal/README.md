# Smart Public Complaint Portal

A full-stack web application built with **FastAPI**, **MongoDB**, and **HTML/CSS/JavaScript** that allows citizens to register, log in, submit public complaints, and track complaint statuses.

## Project Structure

```text
public_complaint_portal/
├── backend/
│   ├── auth.py             # Registration & login API routes (bcrypt password hashing)
│   ├── complaint.py        # Complaint submission, retrieval & status update routes
│   ├── database.py         # MongoDB connection setup
│   ├── main.py             # FastAPI app entry point & CORS middleware
│   ├── models.py           # Pydantic request/response schemas
│   ├── requirements.txt    # Python dependencies
│   └── uploads/            # Directory for uploaded complaint attachments
├── frontend/
│   ├── css/
│   │   └── style.css       # Application stylesheet
│   ├── js/
│   │   ├── api.js          # API helper placeholder
│   │   └── app.js          # Frontend logic placeholder
│   ├── images/             # Static image assets
│   └── templates/          # HTML pages (index, login, register, dashboard, complaint, tracking, admin, about, contact)
├── .env.example            # Example environment variables
├── .gitignore              # Ignored files (pycache, .env, .vscode)
└── README.md               # Project documentation
```

## Prerequisites

- Python 3.10+
- MongoDB running locally on `mongodb://localhost:27017/` (or a remote MongoDB URI)

## Setup & Installation

1. **Create and activate a virtual environment:**
   ```bash
   cd backend
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables (optional):**
   Copy `.env.example` to `backend/.env` and update `MONGO_URI` or `DB_NAME` if needed.

4. **Start the backend server:**
   ```bash
   uvicorn main:app --reload
   ```
   The API will be available at `http://127.0.0.1:8000` (interactive docs at `http://127.0.0.1:8000/docs`).

5. **Open the frontend:**
   Open `frontend/templates/index.html` in your browser (or serve `frontend/` using VS Code Live Server or `python -m http.server 5500` inside `frontend/`).

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check |
| `POST` | `/register` | Register a new user |
| `POST` | `/login` | Authenticate an existing user |
| `POST` | `/complaints` | Submit a new complaint |
| `GET` | `/complaints` | List all complaints |
| `GET` | `/complaints/{complaint_id}` | Get complaint details by ID |
| `PUT` | `/complaints/status` | Update a complaint's status |

## Fixes Applied During Restructuring

- Removed `__pycache__/`, `.vscode/`, and the empty misplaced `backend/uploads/.env`.
- Grouped frontend assets (`css/`, `js/`, `images/`, `templates/`) under `frontend/`.
- Fixed `backend/main.py` by removing duplicate imports/middleware and registering routers after `app = FastAPI(...)`.
- Replaced `backend/complaint.py` (which previously contained HTML code) with a working FastAPI router matching the Pydantic models and frontend payload.
- Populated `backend/requirements.txt` and added `.env.example`, `.gitignore`, and `README.md`.
