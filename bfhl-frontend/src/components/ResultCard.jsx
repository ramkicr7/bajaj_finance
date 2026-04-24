export default function ResultCard({ data }) {
  return (
    <div className="mt-6 bg-slate-900 p-6 rounded-xl border border-slate-700">

      <h2 className="text-xl text-green-400 mb-4">Result</h2>

      <p>Total Trees: {data.summary.total_trees}</p>
      <p>Total Cycles: {data.summary.total_cycles}</p>
      <p>Root: {data.summary.largest_tree_root}</p>

      <div className="mt-4 bg-black p-4 rounded text-green-400 text-sm overflow-auto">
        <pre>{JSON.stringify(data, null, 2)}</pre>
      </div>

    </div>
  );
}