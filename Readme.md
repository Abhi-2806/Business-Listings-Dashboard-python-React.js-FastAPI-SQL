# Business Listings Analytics Dashboard

A full-stack data pipeline and analytics dashboard built with **React**, **FastAPI**, and **SQL Server (SSMS)** that collects, stores, aggregates, and visualizes 550+ business directory listings across cities, categories, and data sources[cite: 18, 20, 21].

---

## Tech Stack

- **Data Collection & Processing:** Python, Playwright (`playwright-stealth`), BeautifulSoup4, Pandas[cite: 21]
- **Database:** Microsoft SQL Server / SQL Server Management Studio (SSMS) (`business_listings_db`)[cite: 21, 24]
- **Backend API:** FastAPI, SQLAlchemy, PyODBC, Pydantic, Uvicorn[cite: 25]
- **Frontend Dashboard:** React.js (Vite), Recharts, Axios[cite: 25]

---

## Project Structure

```text
business-listings-dashboard/
├── Backend_Folder/
│   └── app/
│       ├── __init__.py
│       ├── database.py           # SQL Server (ODBC Driver 17) connection & session
│       ├── models.py             # SQLAlchemy model for listing_master
│       ├── schemas.py            # Pydantic request/response schemas
│       └── main.py               # FastAPI endpoints & CORS configuration
├── frontend/
│   ├── src/
│   │   ├── MetricChartCard.jsx   # Reusable Recharts Bar & Pie chart component
│   │   ├── App.jsx               # Dashboard layout, KPI cards & API integration
│   │   ├── App.css               # Minimal responsive dashboard styling
│   │   └── main.jsx
│   └── package.json
├── scraper/
│   ├── Assignment.py             # Playwright + Stealth scraper for Justdial
│   ├── synthetic_data_creation.py# Structured dataset generator (550 listings)
│   └── justdial_listings.csv     # Cleaned dataset imported into SQL Server
├── business_listings_db.sql      # Exported SQL Server dump (Schema + Data)
└── README.md
```[cite: 19, 21, 25]

---

## Setup & Installation Instructions

### 1. Database Setup (SQL Server / SSMS)
1. Open **SQL Server Management Studio (SSMS)** and connect to your local instance (e.g., `ABHISHEK-2806\SQLEXPRESS`)[cite: 2, 21].
2. Execute `business_listings_db.sql` (or run the schema creation script) to create the `business_listings_db` database and the `listing_master` table (`id`, `business_name`, `category`, `city`, `address`, `phone`, `source`, `created_at`) populated with 550 records[cite: 20, 21, 24].

### 2. Backend Setup (FastAPI)
1. Navigate to the backend directory and install required Python packages:
   ```bash
   cd Backend_Folder
   python -m pip install fastapi uvicorn sqlalchemy pyodbc pydantic
   ```[cite: 5, 25]
2. Update `SERVER_NAME` in `Backend_Folder/app/database.py` if your local SQL Server instance name differs[cite: 2, 25].
3. Start the FastAPI server:
   ```bash
   python -m uvicorn app.main:app --reload
   ```[cite: 5, 25]
4. Verify API endpoints and Swagger documentation at `http://127.0.0.1:8000/docs`[cite: 25].

### 3. Frontend Setup (React + Vite)
1. Open a separate terminal, navigate to `frontend/`, and install Node dependencies:
   ```bash
   cd frontend
   npm install
   npm install recharts axios
   ```[cite: 10, 25]
2. Start the Vite development server:
   ```bash
   npm run dev
   ```[cite: 13, 25]
3. Open `http://localhost:5173/` in your browser to view the live dashboard[cite: 13, 20].

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check confirming FastAPI & SQL Server connectivity |
| `POST` | `/listings/bulk` | Bulk-inserts validated business listings into `listing_master` |
| `GET` | `/dashboard/city-wise` | Returns business counts grouped by `city` |
| `GET` | `/dashboard/category-wise` | Returns business counts grouped by `category` |
| `GET` | `/dashboard/source-wise` | Returns business counts grouped by `source` |[cite: 24, 25]

---

## Challenges Faced & Solutions

1. **Akamai WAF Bot Protection (`edgesuite.net`) During Scraping:**
   - **Challenge:** Automated browser requests to Justdial triggered an Akamai Web Application Firewall IP block (`edgesuite.net` Access Denied), even after launching system Chrome (`channel="chrome"`), disabling `AutomationControlled` flags, and applying `playwright-stealth`[cite: 21].
   - **Solution:** Preserved the complete Playwright + BeautifulSoup scraping pipeline in `Assignment.py` and implemented a structured dataset generator (`synthetic_data_creation.py`) producing 550 deduplicated records across 5 cities, 5 categories, and 3 sources—as permitted by the assignment guidelines when target directories enforce strict WAF blocks[cite: 20, 21].
2. **Database Schema & Column Truncation During Flat File Import:**
   - **Challenge:** Importing the 6-column CSV directly into an 8-column `listing_master` table caused column-count mismatches and string truncation risks on longer addresses[cite: 1, 21].
   - **Solution:** Imported the CSV into a staging table (`listing_master_staging`) with expanded `NVARCHAR(255)` / `NVARCHAR(MAX)` lengths, then executed an `INSERT INTO listing_master` query to auto-populate `id` (`IDENTITY(1,1)`) and `created_at` (`GETDATE()`)[cite: 1, 21].
3. **Windows PowerShell Execution Policy & Relative Imports:**
   - **Challenge:** Windows PowerShell blocked `npm.ps1` script execution by default, and running backend modules directly triggered Python relative import errors[cite: 3, 9].
   - **Solution:** Configured `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` for local npm scripts and launched FastAPI cleanly as a package from `Backend_Folder` using `python -m uvicorn app.main:app --reload`[cite: 4, 9].