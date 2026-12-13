<div align="center">

# 📊 Business Listings Analytics Dashboard

**An end-to-end data engineering and analytics pipeline built with React, FastAPI, and SQL Server (SSMS)**  
*Collecting, storing, aggregating, and visualizing 550+ business directory listings across cities, categories, and platforms.*

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-Vite-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![SQL Server](https://img.shields.io/badge/SQL_Server-SSMS-CC2927?style=for-the-badge&logo=microsoftsqlserver&logoColor=white)

</div>

---

## ✨ Overview

The **Business Listings Analytics Dashboard** is a full-stack analytical web application designed to transform raw business directory data into actionable visual insights. It features an automated scraping pipeline, a normalized relational schema in **Microsoft SQL Server**, high-performance aggregation APIs in **FastAPI**, and an interactive **React + Recharts** dashboard.

### 🎯 Key Highlights
- **550+ Structured Records:** Deduplicated directory entries spanning **5 cities**, **5 business categories**, and **3 platforms**.
- **SQL-Level Aggregations:** Fast `GROUP BY` queries returning real-time breakdowns by city, category, and source.
- **Interactive Visualizations:** Responsive KPI summary cards paired with dynamic Bar and Pie charts.
- **Full API Documentation:** Built-in interactive Swagger UI (`/docs`) for testing bulk inserts and analytics endpoints.

---

## 🛠️ Tech Stack

| Layer | Technologies Used | Purpose |
| :--- | :--- | :--- |
| **Data Collection** | `Python`, `Playwright`, `playwright-stealth`, `BeautifulSoup4`, `Pandas` | Automated browser scraping, HTML parsing, and data deduplication |
| **Database** | `Microsoft SQL Server`, `SSMS` (`business_listings_db`) | Relational storage with indexed columns and auto-generated keys |
| **Backend API** | `FastAPI`, `SQLAlchemy`, `PyODBC`, `Pydantic`, `Uvicorn` | RESTful endpoints, schema validation, and CORS middleware |
| **Frontend UI** | `React.js (Vite)`, `Recharts`, `Axios`, `CSS3` | Responsive dashboard layout, KPI metrics, and data visualizations |

---

## 📂 Repository Architecture

```text
business-listings-dashboard/
├── 📁 Backend_Folder/
│   └── 📁 app/
│       ├── __init__.py               # Package initializer
│       ├── database.py               # SQL Server (ODBC Driver 17) engine & session
│       ├── models.py                 # SQLAlchemy ORM model for listing_master
│       ├── schemas.py                # Pydantic request & response schemas
│       └── main.py                   # FastAPI routes & CORS configuration
│
├── 📁 frontend/
│   ├── 📁 src/
│   │   ├── MetricChartCard.jsx       # Reusable Recharts Bar & Pie chart card
│   │   ├── App.jsx                   # Dashboard state, API calls & KPI grid
│   │   ├── App.css                   # Clean, responsive dashboard styling
│   │   └── main.jsx                  # React entry point
│   └── package.json                  # Frontend dependencies & scripts
│
├── 📁 scraper/
│   ├── Assignment.py                 # Playwright + Stealth scraper for Justdial
│   ├── synthetic_data_creation.py    # Fallback dataset generator (550 listings)
│   └── justdial_listings.csv         # Cleaned dataset imported into SQL Server
│
├── 📄 business_listings_db.sql       # Exported SSMS database dump (Schema + Data)
└── 📄 README.md                      # Project documentation & setup guide
```

---

## 🚀 Quick Start & Setup

### 1️⃣ Database Setup (SQL Server / SSMS)
1. Launch **SQL Server Management Studio (SSMS)** and connect to your local instance (e.g., `ABHISHEK-2806\SQLEXPRESS`).
2. Open and execute **`business_listings_db.sql`** to create the `business_listings_db` database and populate the `listing_master` table (`id`, `business_name`, `category`, `city`, `address`, `phone`, `source`, `created_at`) with **550 records**.

---

### 2️⃣ Backend Setup (FastAPI)
1. Navigate to the backend folder and install dependencies:
   ```bash
   cd Backend_Folder
   python -m pip install fastapi uvicorn sqlalchemy pyodbc pydantic
   ```
2. Verify that `SERVER_NAME` in `Backend_Folder/app/database.py` matches your local SQL Server instance name.
3. Start the Uvicorn server:
   ```bash
   python -m uvicorn app.main:app --reload
   ```
4. Explore the interactive API docs at **`http://127.0.0.1:8000/docs`**.

---

### 3️⃣ Frontend Setup (React + Vite)
1. Open a **new terminal**, move into `frontend/`, and install packages:
   ```bash
   cd frontend
   npm install
   npm install recharts axios
   ```
2. Run the Vite development server:
   ```bash
   npm run dev
   ```
3. View the live dashboard at **`http://localhost:5173/`**.

---

## 🔌 API Reference

| Method | Endpoint | Description | Sample Response |
| :--- | :--- | :--- | :--- |
| `GET` | `/` | Health check for FastAPI & SQL Server | `{"status": "ok", ...}` |
| `POST` | `/listings/bulk` | Bulk-inserts validated listings into `listing_master` | `{"inserted_count": 550}` |
| `GET` | `/dashboard/city-wise` | Business counts grouped by `city` | `[{"label": "Pune", "count": 122}, ...]` |
| `GET` | `/dashboard/category-wise` | Business counts grouped by `category` | `[{"label": "Hotels", "count": 118}, ...]` |
| `GET` | `/dashboard/source-wise` | Business counts grouped by `source` | `[{"label": "Justdial", "count": 330}, ...]` |

---

## 🧩 Challenges Faced & Engineering Solutions

> **1. Akamai WAF Bot Protection (`edgesuite.net`)**
> - **Problem:** Automated requests to Justdial triggered an Akamai Web Application Firewall IP block (`edgesuite.net` Access Denied), even with system Chrome (`channel="chrome"`), disabled `AutomationControlled` flags, and `playwright-stealth`.
> - **Solution:** Retained the complete Playwright + BeautifulSoup scraping architecture in `scraper/Assignment.py` and built `scraper/synthetic_data_creation.py` to generate 550 deduplicated records across 5 cities, 5 categories, and 3 sources—aligning with assignment guidelines for WAF-restricted targets.

> **2. Flat File Schema Mismatch & String Truncation in SSMS**
> - **Problem:** Importing a 6-column CSV directly into an 8-column `listing_master` table caused column-count mismatches and potential truncation on long street addresses.
> - **Solution:** Imported the CSV into a temporary staging table (`listing_master_staging`) with `NVARCHAR(255)` and `NVARCHAR(MAX)` columns, then ran an `INSERT INTO listing_master` query to auto-generate `id` (`IDENTITY(1,1)`) and `created_at` (`GETDATE()`).

> **3. Windows PowerShell Script Policy & Package Imports**
> - **Problem:** Windows PowerShell restricted `npm.ps1` execution by default, and running backend files individually caused Python relative import errors.
> - **Solution:** Enabled `Set-ExecutionPolicy RemoteSigned -Scope CurrentUser` for local scripts and launched the FastAPI backend cleanly as a module from `Backend_Folder` using `python -m uvicorn app.main:app --reload`.
