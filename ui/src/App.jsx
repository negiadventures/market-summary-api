import React, { useState, useEffect } from 'react';
import MarketSummary from './MarketSummary';

function App() {
  const [date, setDate] = useState('2021-01-05');
  const [summaryData, setSummaryData] = useState(null);

  useEffect(() => {
    const fetchSummary = async () => {
      try {
        const res = await fetch(`http://localhost:8000/summary?date=${date}`);
        const data = await res.json();
        setSummaryData(data);
      } catch (err) {
        console.error('Error fetching summary:', err);
      }
    };

    fetchSummary();
  }, [date]);

  return (
    <div className="min-h-screen bg-gray-900 text-white p-6">
      <h1 className="text-3xl font-bold mb-4">📊 Daily Market Dashboard</h1>

      <div className="mb-6">
        <label className="block mb-1">Select Date:</label>
        <input
          type="date"
          value={date}
          onChange={(e) => setDate(e.target.value)}
          className="text-black px-2 py-1 rounded"
        />
      </div>

      <MarketSummary data={summaryData} />
    </div>
  );
}

export default App;