import React, { useEffect, useMemo, useState } from "react";

const defaultParamsByShape = {
  rectangular: { length: 2, width: 1, height: 1 },
  cylinder: { radius: 0.5, height: 1.5 },
};

// Optional override; we'll also try relative proxy '/api' first
const API_BASE = (typeof process !== 'undefined' && process.env && process.env.REACT_APP_API_BASE) || "http://localhost:8000";

export default function PrismSelector({ selection, onShapeChange, onParamsChange }) {
  const [shape, setShape] = useState(selection.shape);
  const [params, setParams] = useState(selection.params);
  // Keep string values for inputs so users can clear and type freely
  const [inputValues, setInputValues] = useState(() => Object.fromEntries(Object.entries(selection.params).map(([k, v]) => [k, String(v ?? "")])))
  const [availablePlugins, setAvailablePlugins] = useState({ 
    rectangular: { name: "rectangular", parameters: { length: "Length", width: "Width", height: "Height" } }
  });
  const [installSource, setInstallSource] = useState("");
  const [installing, setInstalling] = useState(false);

  useEffect(() => { onShapeChange?.(shape); }, [shape]);
  useEffect(() => { onParamsChange?.(params); }, [params]);

  // Both rectangular and cylinder are built-in plugins

  const fields = useMemo(() => {
    const meta = availablePlugins[shape];
    if (!meta) return [];
    return Object.entries(meta.parameters || {}).map(([key, label]) => ({ key, label }));
  }, [shape, availablePlugins]);

  function handleParamChange(key, value) {
    setInputValues(prev => ({ ...prev, [key]: value }));
    if (value === "" || value === "-") {
      // Keep params unchanged while user is editing empty/negative sign
      return;
    }
    const num = Number(value);
    setParams(prev => ({ ...prev, [key]: isNaN(num) ? prev[key] : num }));
  }

  function handleShapeChange(e) {
    const next = e.target.value;
    setShape(next);
    const nextDefaults = defaultParamsByShape[next] || {};
    setParams(nextDefaults);
    setInputValues(Object.fromEntries(Object.entries(nextDefaults).map(([k, v]) => [k, String(v ?? "")])))
  }

  // Fetch available plugins from backend
  const fetchPlugins = async () => {
    // Try relative proxy first, then absolute API_BASE
    const urls = [
      `/api/prisms/plugins/`,
      `${API_BASE}/api/prisms/plugins/`,
    ];
    for (const url of urls) {
      try {
        console.log(`[DEBUG] Fetching plugins from: ${url}`);
        const res = await fetch(url);
        console.log(`[DEBUG] Response status: ${res.status}`);
        if (!res.ok) continue;
        const data = await res.json();
        console.log('[DEBUG] Fetched data:', data);
        if (data && data.plugins) {
          setAvailablePlugins(data.plugins);
          console.log('[DEBUG] Plugins state updated.');
          return;
        }
      } catch (error) {
        console.error(`[DEBUG] Fetch error for ${url}:`, error);
        /* try next */
      }
    }
  };

  useEffect(() => { fetchPlugins(); }, []);

  // Refresh when tab regains focus (useful if user installed via shell)
  useEffect(() => {
    const onFocus = () => { fetchPlugins(); };
    window.addEventListener('focus', onFocus);
    return () => window.removeEventListener('focus', onFocus);
  }, []);

  console.log('[DEBUG] Rendering with available plugins:', availablePlugins);

  async function handleInstall() {
    if (!installSource.trim()) return;
    setInstalling(true);
    try {
      await fetch(`${API_BASE}/api/prisms/plugins/install/`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ source: installSource.trim() }),
      });
      // Refresh list
      await fetchPlugins();
    } finally {
      setInstalling(false);
    }
  }

  return (
    <div>
      <div className="field" style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
        <label>Shape</label>
        <select value={shape} onChange={handleShapeChange}>
          {Object.keys(availablePlugins).map(key => (
            <option key={key} value={key}>{key}</option>
          ))}
        </select>
        <button type="button" onClick={fetchPlugins}>Refresh</button>
      </div>

      {fields.map(f => (
        <div className="field" key={f.key}>
          <label>{f.label}</label>
          <input
            type="number"
            step="0.1"
            value={inputValues[f.key] ?? ""}
            onChange={e => handleParamChange(f.key, e.target.value)}
          />
        </div>
      ))}

      <div className="field" style={{ marginTop: 12 }}>
        <label>Install plugin (pip or Git URL)</label>
        <div style={{ display: "flex", gap: 8 }}>
          <input placeholder="e.g. git+https://... or package-name" value={installSource} onChange={e => setInstallSource(e.target.value)} />
          <button disabled={installing} onClick={handleInstall}>{installing ? "Installing..." : "Install"}</button>
        </div>
      </div>
    </div>
  );
}


