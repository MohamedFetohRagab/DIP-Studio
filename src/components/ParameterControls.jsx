export default function ParameterControls({ operation, values, onChange }) {
  if (!operation || operation.params.length === 0) return null;
  return (
    <div className="params">
      {operation.params.map((param) => (
        <label key={param.key} className="param">
          <span>{param.label}: <strong>{values[param.key]}</strong></span>
          {param.options ? (
            <select
              value={values[param.key]}
              onChange={(e) => onChange(param.key, Number(e.target.value))}
            >
              {param.options.map((opt) => (
                <option key={opt} value={opt}>{opt} × {opt}</option>
              ))}
            </select>
          ) : (
            <input
              type="range"
              min={param.min}
              max={param.max}
              step={param.step}
              value={values[param.key]}
              onChange={(e) => onChange(param.key, Number(e.target.value))}
            />
          )}
        </label>
      ))}
    </div>
  );
}
