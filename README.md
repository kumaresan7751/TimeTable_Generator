# Tamil Nadu Engineering College - Automated Timetable Generator (Anna University Pattern)

A full-stack, conflict-free Automated Timetable Generation System tailored for **Anna University affiliated Engineering Colleges in Tamil Nadu** (Regulation 2021 / 2025 structure).

## Key Features
- **Anna University Schedule Structure**: Monday to Saturday (or Monday to Friday configurable), 7 periods/day (50 mins each), Morning Tea Break (10:30–10:45 AM), Lunch Break (12:25–01:15 PM), and Afternoon Break.
- **Zero-Clash Constraint Solver**:
  - Prevents faculty double-booking across different years/sections at the same day & period.
  - Prevents laboratory room clashes across departments/years.
  - Allocates **3 continuous periods** for Practical / Lab sessions (Morning block: Periods 2–4 or Afternoon block: Periods 5–7).
  - Balances theory subjects evenly across the week (avoids repeating the same theory subject consecutively unless required).
  - Supports dedicated slots for **Placement Training / Naan Mudhalvan / Library / Mentoring / Anna University Audit Courses**.
- **Preloaded Tamil Nadu Engineering Sample Dataset**: Ready-to-run CSE department data (II Year, III Year, IV Year) with realistic Anna University subject codes (e.g., CS3301, CS3452, CS3501, CCS335).
- **Custom Data Management**: Add/remove Departments, Years/Sections, Faculty, Labs, and Subjects via the web interface, or reset to sample data anytime.
- **Export & Print**: Export generated timetables directly to **Excel (.xlsx)** or **Print-ready PDF view**.

---

## Local Setup & Run

1. **Extract the ZIP folder** and open a terminal inside `tn_engineering_timetable_generator`.
2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # Linux/Mac:
   source venv/bin/activate
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the application:**
   ```bash
   python app.py
   ```
5. Open your browser at: `http://127.0.0.1:5000`

---

## Cloud Deployment (Render / Railway / PythonAnywhere)

### Option A: Render.com (Free Tier)
1. Push this folder to a GitHub repository.
2. Log in to [Render](https://render.com) -> **New +** -> **Web Service**.
3. Connect your GitHub repository.
4. Set:
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Click **Deploy Web Service**.

### Option B: PythonAnywhere
1. Upload the ZIP file to PythonAnywhere Files tab and unzip it.
2. Create a virtualenv and install `requirements.txt`.
3. Configure the WSGI file to point to `app.py` (`from app import app as application`).
