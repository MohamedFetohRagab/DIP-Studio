// API layer: all image processing happens in the Flask backend.
export async function processImage(file, operation, params) {
  const form = new FormData();
  form.append("image", file);
  form.append("operation", operation);
  form.append("params", JSON.stringify(params));
  const res = await fetch("/api/image/process", { method: "POST", body: form });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.error || "Processing failed. Is the backend running?");
  return data;
}
