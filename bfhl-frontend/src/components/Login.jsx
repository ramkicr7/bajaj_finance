import { useState } from "react";

export default function Login({ onLogin }) {
  const [name, setName] = useState("");

  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-950">

      <div className="bg-slate-900 p-8 rounded-2xl w-80 shadow-xl border border-slate-700">

        <h2 className="text-2xl font-bold mb-6 text-center text-blue-400">
          BFHL Analyzer
        </h2>

        <input
          className="w-full p-3 mb-4 rounded bg-slate-800 border border-slate-600 text-white"
          placeholder="Enter name"
          value={name}
          onChange={(e) => setName(e.target.value)}
        />

        <button
          onClick={() => onLogin(name)}
          className="w-full p-3 rounded bg-blue-500 hover:bg-blue-600 transition"
        >
          Enter
        </button>

      </div>
    </div>
  );
}