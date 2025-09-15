import React, { useEffect, useMemo, useState } from "react";
import ThreeDViewer from "./ThreeDViewer";

// Optional override; we'll also try relative proxy '/api' first
const API_BASE = (typeof process !== 'undefined' && process.env && process.env.REACT_APP_API_BASE) || "http://localhost:8000";

export default function PrismViewer({ selection }) {
  const { shape, params } = selection;
  const [result, setResult] = useState({ volume: 0, surface_area: 0 });
  const query = useMemo(() => new URLSearchParams({ shape, ...params }).toString(), [shape, params]);

  useEffect(() => {
    async function run() {
      try {
        // Try proxy then absolute
        const urls = [
          `/api/prisms/compute/?${query}`,
          `${API_BASE}/api/prisms/compute/?${query}`,
        ];
        let ok = false;
        for (const url of urls) {
          try {
            const res = await fetch(url);
            if (!res.ok) continue;
            const data = await res.json();
            setResult(data);
            ok = true;
            break;
          } catch (_) {}
        }
        if (!ok) throw new Error('No backend');
      } catch (_) {
        // Fallback: compute locally for rectangular only
        if (shape === "rectangular") {
          const { length = 0, width = 0, height = 0 } = params;
          const volume = length * width * height;
          const surface_area = 2 * (length * width + width * height + length * height);
          setResult({ volume, surface_area, computed_locally: true });
        }
      }
    }
    run();
  }, [query]);

  return (
    <div>
      <div style={{ display: "flex", gap: 12, marginBottom: 12 }}>
        <div className="panel" style={{ flex: 1 }}>
          <div><strong>Volume</strong>: {Number(result.volume).toFixed(3)}</div>
          <div><strong>Surface Area</strong>: {Number(result.surface_area).toFixed(3)}</div>
        </div>
      </div>
      <ThreeDViewer selection={selection} />
    </div>
  );
}


