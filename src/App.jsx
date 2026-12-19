import { useState } from "react";
import ImageUploader from "./components/ImageUploader.jsx";
import OperationSelector from "./components/OperationSelector.jsx";
import ParameterControls from "./components/ParameterControls.jsx";
import ImageComparison from "./components/ImageComparison.jsx";
import { processImage } from "./services/imageApi.js";

export default function App() {
  const [image, setImage] = useState(null);
  const [operation, setOperation] = useState(null);
  const [params, setParams] = useState({});
  const [result, setResult] = useState(null);
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  function selectOperation(op) {
    setOperation(op);
    setParams(Object.fromEntries(op.params.map((p) => [p.key, p.value])));
  }

  async function apply() {
    if (!image || !operation || loading) return;
    setLoading(true);
    setError("");
    try {
      const data = await processImage(image.file, operation.id, params);
      setResult(data);
      setHistory((prev) => [
        { id: Date.now(), label: operation.label, algorithm: data.algorithm, image: data.image },
        ...prev,
      ]);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function useResultAsInput() {
    if (!result) return;
    const blob = await (await fetch(`data:image/png;base64,${result.image}`)).blob();
    const file = new File([blob], "processed.png", { type: "image/png" });
    setImage({
      file,
      url: URL.createObjectURL(blob),
      width: result.result.width,
      height: result.result.height,
      name: "processed.png (previous result)",
    });
    setResult(null);
  }

  function download() {
    const a = document.createElement("a");
    a.href = `data:image/png;base64,${result.image}`;
    a.download = `processed-${operation.id}.png`;
    a.click();
  }

  return (
    <div className="page">
      <header className="topbar">
        <div className="wrap topbar-inner">
          <span className="logo">DIP<span className="ember">.</span>Studio</span>
          <span className="topbar-note">Digital Image Processing</span>
        </div>
      </header>

      <main className="wrap">
        <section className="hero">
          <h1>Image Processing Studio</h1>
          <p>
            Upload an image, choose what you want to do, and see the result.
            Every algorithm is implemented manually in Python with NumPy — no ready-made filters.
          </p>
        </section>

        <section className="panel">
          <h2>1. Upload your image</h2>
          <ImageUploader image={image} onSelect={(img) => { setImage(img); setResult(null); }} />
        </section>

        <section className="panel fog">
          <h2>2. Choose an operation</h2>
          <OperationSelector selected={operation} onSelect={selectOperation} />
          <ParameterControls
            operation={operation}
            values={params}
            onChange={(key, value) => setParams((p) => ({ ...p, [key]: value }))}
          />
          <div className="actions">
            <button className="primary" disabled={!image || !operation || loading} onClick={apply}>
              {loading ? "Processing..." : "Apply"}
            </button>
            {result && (
              <>
                <button className="secondary" onClick={download}>Download result</button>
                <button className="secondary" onClick={useResultAsInput}>Use result as input</button>
              </>
            )}
          </div>
          {error && <p className="error">{error}</p>}
          {result && (
            <p className="meta">
              Algorithm used: <strong>{result.algorithm}</strong> · processed in {result.duration_ms} ms
            </p>
          )}
        </section>

        <section className="panel">
          <h2>3. Compare</h2>
          <ImageComparison original={image} result={result} />
          {!image && <p className="meta">Your original and processed images will appear side by side here.</p>}
        </section>

        {history.length > 0 && (
          <section className="panel fog">
            <h2>History</h2>
            <div className="history">
              {history.map((item) => (
                <figure key={item.id} className="history-item">
                  <img src={`data:image/png;base64,${item.image}`} alt={item.label} />
                  <figcaption>{item.label}<br /><span>{item.algorithm}</span></figcaption>
                </figure>
              ))}
            </div>
          </section>
        )}
      </main>

      <footer className="footer">
        <div className="wrap">
          Digital Image Processing — Image Processing Studio · React + Flask · Algorithms implemented manually with NumPy
        </div>
      </footer>
    </div>
  );
}
