# GaibSec 🔮  
*Unseen Threats, Intelligent Defense*

GaibSec is an AI-powered cybersecurity platform that detects invisible threats in system logs.  
Built for hackathons, it combines rule-based heuristics with simulated AI recommendations.

## Features
- Upload log files (txt, log, json)
- Hybrid threat detection (Brute Force, SQLi, Port Scan)
- AI-style actionable recommendations
- Real-time analysis dashboard

## Tech Stack
- **Backend**: FastAPI (Python)
- **Frontend**: React + Vite
- **AI Logic**: Hybrid rule + prompt simulation (no API key required)

## Getting Started
1. Backend: `cd backend && pip install -r requirements.txt && python main.py`
2. Frontend: `cd frontend && npm install && npm run dev`
3. Open http://localhost:5173

## Demo Log
Upload the sample log in `/backend/logs/demo.log` to see detection in action.


---

## 🚀 How to Run GaibSec (Step‑by‑Step)

### 1️⃣ Clone or Create the Project Folder  
If you haven’t already, create the folder structure shown above and copy all source files.

### 2️⃣ Run the Backend (FastAPI)

Open a terminal **inside the `backend` folder** and follow these steps:

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS / Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Start the FastAPI server
python main.py