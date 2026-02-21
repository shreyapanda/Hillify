import { useState } from "react";
import "./App.css";

function App() {
  const [query, setQuery] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async () => {
    setError("");
    setResult(null);
    setLoading(true);   // 🔥 START LOADING

    try {
      const response = await fetch("http://127.0.0.1:8000/plan-trip", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ query: query })
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error("Server error");
      }

      setResult(data);
    } catch (err) {
      console.error(err);
      setError("Error connecting to backend.");
    } finally {
      setLoading(false);   // 🔥 STOP LOADING
    }
  };

  return (
    <div className="app-container">
      <h1 className="title">Hillify 🏔️</h1>

      <div className="card">
        <h2>Plan Your Journey</h2>

        <input
          type="text"
          placeholder="e.g., 3 day trip to Rishikesh"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />

        <button onClick={handleSubmit} disabled={loading}>
          {loading ? "Planning..." : "Plan My Trip"}
        </button>
      </div>

      {/* 🔥 Loading Indicator */}
      {loading && (
        <div className="loading-box">
          <div className="spinner"></div>
          <p>Pahadi AI is planning your trip...</p>
        </div>
      )}

      {error && <div className="error-box">{error}</div>}

      {result && (
        <div className="result-card">
          <h3>🗺 Your Travel Plan</h3>
          <p style={{ whiteSpace: "pre-line" }}>
            {result.ai_generated_plan}
          </p>
        </div>
      )}
    </div>
  );
}

export default App;