import { useRef, useState } from "react";

export default function ImageUploader({ image, onSelect }) {
  const inputRef = useRef(null);
  const [dragging, setDragging] = useState(false);
  const [error, setError] = useState("");

  function handleFile(file) {
    if (!file) return;
    if (!["image/jpeg", "image/png"].includes(file.type)) {
      setError("Only JPG, JPEG and PNG images are supported.");
      return;
    }
    if (file.size > 10 * 1024 * 1024) {
      setError("Image is too large. Maximum size is 10 MB.");
      return;
    }
    setError("");
    const url = URL.createObjectURL(file);
    const img = new Image();
    img.onload = () => onSelect({ file, url, width: img.width, height: img.height, name: file.name });
    img.src = url;
  }

  return (
    <div
      className={`uploader ${dragging ? "dragging" : ""}`}
      onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
      onDragLeave={() => setDragging(false)}
      onDrop={(e) => { e.preventDefault(); setDragging(false); handleFile(e.dataTransfer.files[0]); }}
      onClick={() => inputRef.current.click()}
      role="button"
      tabIndex={0}
    >
      <input ref={inputRef} type="file" accept=".jpg,.jpeg,.png" hidden
        onChange={(e) => handleFile(e.target.files[0])} />
      {image ? (
        <>
          <p className="uploader-title">{image.name}</p>
          <p className="uploader-sub">{image.width} × {image.height} px — click or drop to replace</p>
        </>
      ) : (
        <>
          <p className="uploader-title">Drop your image here</p>
          <p className="uploader-sub">or click to browse — JPG, JPEG or PNG, up to 10 MB</p>
        </>
      )}
      {error && <p className="error">{error}</p>}
    </div>
  );
}
