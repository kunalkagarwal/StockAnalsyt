import React, { useEffect, useState } from 'react';

export default function StockChart({ ticker }) {
  const [data, setData] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    setData(null);
    setError(null);
    fetch('http://127.0.0.1:8000/api/recommend', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ticker, lookback_days: 180 }),
    })
      .then(async (r) => {
        if (!r.ok) {
          const text = await r.text();
          throw new Error(text || 'Request failed');
        }
        return r.json();
      })
      .then((res) => setData(res))
      .catch((err) => {
        console.error('Error fetching data:', err);
        setError(err.message);
      });
  }, [ticker]);

  if (error) return <div style={{ color: 'red' }}>Error: {error}</div>;
  if (!data) return <div>Loading...</div>;
  if (!data.reasons) return <div>No recommendation data found.</div>;

  return (
    <div>
      <h3>{data.ticker}</h3>
      <p>
        Recommendation: <b>{data.action}</b> — Sell {data.percent_to_sell}% of your
        portfolio.
      </p>
      <h4>Reasons:</h4>
      <ul>
        {data.reasons.map((r, i) => (
          <li key={i}>{r}</li>
        ))}
      </ul>
      {data.explanation && (
        <>
          <h4>LLM Explanation</h4>
          <p>{data.explanation}</p>
        </>
      )}
    </div>
  );
}