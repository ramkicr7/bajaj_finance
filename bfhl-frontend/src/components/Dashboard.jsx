import { useState } from "react";
import axios from "axios";
import ResultCard from "./ResultCard";

export default function Dashboard() {
  const [input, setInput] = useState("");
  const [result, setResult] = useState(null);

  const handleSubmit = async () => {
    try {
      const res = await axios.post(
        "https://bajaj-finance-1-urch.onrender.com/bfhl",
        {
          data: input.split(",").map((i) => i.trim()),
        }
      );
      setResult(res.data);
    } catch {
      alert("API Error");
    }
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white p-6">

      <h1 className="text-4xl font-bold mb-6 text-blue-400">
        BFHL Analyzer 🚀
      </h1>

      <div className="bg-slate-900 p-6 rounded-xl border border-slate-700">

        <textarea
          className="w-full p-3 rounded bg-slate-800 border border-slate-600 mb-4"
          rows={4}
          placeholder="A->B, B->C, hello"
          onChange={(e) => setInput(e.target.value)}
        />

        <button
          onClick={handleSubmit}
          className="px-6 py-2 bg-blue-500 rounded hover:bg-blue-600"
        >
          Analyze
        </button>

      </div>

      {result && <ResultCard data={result} />}

    </div>
  );
}