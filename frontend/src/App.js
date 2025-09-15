import React, { useMemo, useState } from "react";
import PrismSelector from "./components/PrismSelector";
import PrismViewer from "./components/PrismViewer";

export default function App() {
  const [shape, setShape] = useState("rectangular");
  const [params, setParams] = useState({ length: 2, width: 1, height: 1 });

  const selection = useMemo(() => ({ shape, params }), [shape, params]);

  return (
    <div className="app">
      <header className="app-header">Prism Viewer</header>
      <div className="layout">
        <div className="panel">
          <PrismSelector
            selection={selection}
            onShapeChange={setShape}
            onParamsChange={setParams}
          />
        </div>
        <div className="panel">
          <PrismViewer selection={selection} />
        </div>
      </div>
    </div>
  );
}


