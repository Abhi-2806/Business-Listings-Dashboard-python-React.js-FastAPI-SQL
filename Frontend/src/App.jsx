import { useEffect, useState } from "react";
import axios from "axios";
import MetricChartCard from "./components/MetricChartCard";
import "./App.css";

const API_BASE_URL = "http://127.0.0.1:8000";

export default function App() {
  const [cityData, setCityData] = useState([]);
  const [categoryData, setCategoryData] = useState([]);
  const [sourceData, setSourceData] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    async function fetchDashboardData() {
      try {
        setLoading(true);
        const [cityRes, categoryRes, sourceRes] = await Promise.all([
          axios.get(`${API_BASE_URL}/dashboard/city-wise`),
          axios.get(`${API_BASE_URL}/dashboard/category-wise`),
          axios.get(`${API_BASE_URL}/dashboard/source-wise`),
        ]);

        setCityData(cityRes.data);
        setCategoryData(categoryRes.data);
        setSourceData(sourceRes.data);
        setError("");
      } catch (err) {
        console.error(err);
        setError("Failed to connect to FastAPI backend. Ensure uvicorn is running on port 8000.");
      } finally {
        setLoading(false);
      }
    }

    fetchDashboardData();
  }, []);

  const totalListings = cityData.reduce((sum, item) => sum + item.count, 0);

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <div>
          <h1>Business Listings Analytics Dashboard</h1>
          <p>Aggregated directory insights powered by FastAPI & SQL Server</p>
        </div>
      </header>

      {loading && <div className="status-banner">Loading dashboard metrics...</div>}
      {error && <div className="status-banner error">{error}</div>}

      {!loading && !error && (
        <>
          <section className="kpi-grid">
            <div className="kpi-card">
              <span>Total Listings</span>
              <h2>{totalListings}</h2>
            </div>
            <div className="kpi-card">
              <span>Cities Covered</span>
              <h2>{cityData.length}</h2>
            </div>
            <div className="kpi-card">
              <span>Business Categories</span>
              <h2>{categoryData.length}</h2>
            </div>
            <div className="kpi-card">
              <span>Data Sources</span>
              <h2>{sourceData.length}</h2>
            </div>
          </section>

          <section className="charts-grid">
            <MetricChartCard
              title="City-wise Business Count"
              data={cityData}
              chartType="bar"
            />
            <MetricChartCard
              title="Category-wise Business Count"
              data={categoryData}
              chartType="bar"
            />
            <MetricChartCard
              title="Source-wise Business Count"
              data={sourceData}
              chartType="pie"
            />
          </section>
        </>
      )}
    </div>
  );
}