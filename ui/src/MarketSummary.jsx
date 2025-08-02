import React from "react";

function extractHtml(raw) {
  if (!raw) return "";

  // Remove ```html ... ``` wrapper
  let html = raw.replace(/```html\n([\s\S]*?)\n```/, "$1").trim();

  // Remove inline styles
  html = html.replace(/ style="[^"]*"/g, "");

  // Optional: Add Tailwind classes to <table>, <th>, <td> if not already present
  html = html.replace(/<table>/g, '<table class="table-auto border border-gray-300 w-full text-sm">');
  html = html.replace(/<th>/g, '<th class="border px-2 py-1 font-semibold text-left bg-gray-100">');
  html = html.replace(/<td>/g, '<td class="border px-2 py-1">');

  return html;
}

const formatPercent = (value) => `${value.toFixed(2)}%`;
const formatPrice = (price) => price.toFixed(2);

const LabelBadge = ({ label }) => (
  <span className="bg-gray-700 text-white px-2 py-1 rounded-full text-sm">
    {label}
  </span>
);

const IndexRow = ({ name, open, close, percent }) => {
  const trendIcon = percent >= 0 ? "🟢" : "🔴";
  const trendColor = percent >= 0 ? "text-green-400" : "text-red-400";

  return (
    <div className="text-sm mb-2">
      <strong>{name}</strong>:<br />
      Open: {formatPrice(open)}<br />
      Close: {formatPrice(close)}<br />
      <span className={trendColor}>
        {trendIcon} {formatPercent(percent)}
      </span>
    </div>
  );
};

export default function MarketSummary({ data }) {
  if (!data) return <p>Loading...</p>;

  const {
    date,
    sp500_open,
    sp500_close,
    sp500_change,
    nasdaq_open,
    nasdaq_close,
    nasdaq_change,
    dow_open,
    dow_close,
    dow_change,
    top_headlines,
    gpt_summary,
    labels
  } = data;

  const parsedLabels = labels?.split(/(?=[A-Z])/) || [];

  return (
    <div>
      <h2 className="text-2xl font-bold mb-4">📅 Date: {date}</h2>

      {/* <div className="mb-6">
        <h3 className="text-xl font-semibold mb-2">📉 Index Performance</h3>
        <IndexRow name="S&P 500" open={sp500_open} close={sp500_close} percent={sp500_change} />
        <IndexRow name="Nasdaq" open={nasdaq_open} close={nasdaq_close} percent={nasdaq_change} />
        <IndexRow name="Dow Jones" open={dow_open} close={dow_close} percent={dow_change} />
      </div> */}

      {/* <div className="mb-6"> */}
<div className="prose prose-invert prose-lg max-w-4xl mx-auto bg-gray-800 p-6 rounded-xl shadow-lg">
  <div dangerouslySetInnerHTML={{ __html: extractHtml(gpt_summary) }}></div>
</div>
      {/* </div> */}
    </div>
  );
}