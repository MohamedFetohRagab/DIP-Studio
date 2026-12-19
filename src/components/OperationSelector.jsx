import { CATEGORIES } from "../utils/operations.js";

export default function OperationSelector({ selected, onSelect }) {
  return (
    <div className="operations">
      {CATEGORIES.map((category) => (
        <div key={category.name} className="op-category">
          <h3>{category.name}</h3>
          <div className="op-list">
            {category.operations.map((op) => (
              <button
                key={op.id}
                className={`op-btn ${selected?.id === op.id ? "active" : ""}`}
                onClick={() => onSelect(op)}
              >
                {op.label}
              </button>
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}
