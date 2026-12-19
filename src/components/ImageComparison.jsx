export default function ImageComparison({ original, result }) {
  if (!original) return null;
  return (
    <div className="comparison">
      <figure className="card">
        <figcaption>Original — {original.width} × {original.height} px</figcaption>
        <img src={original.url} alt="Original" />
      </figure>
      <figure className="card">
        <figcaption>
          {result
            ? `Processed — ${result.result.width} × ${result.result.height} px · ${result.result.mode}`
            : "Processed result will appear here"}
        </figcaption>
        {result ? (
          <img src={`data:image/png;base64,${result.image}`} alt="Processed" />
        ) : (
          <div className="placeholder">Choose an operation and press Apply</div>
        )}
      </figure>
    </div>
  );
}
