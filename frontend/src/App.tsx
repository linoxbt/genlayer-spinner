import { useState } from "react";
import { GenLayerSpinner } from "./components/GenLayerSpinner";
import "./App.css";

const SIZES = [16, 24, 40, 96];

function App() {
  const [loop, setLoop] = useState(true);

  return (
    <div className="page">
      <header className="page-header">
        <h1>GenLayer Spinner</h1>
        <p>
          A 10-second, seamlessly looping Lottie loading spinner built from the
          official GenLayer mark and Kinetic Cobalt (<code>#110FFF</code>) —
          designed for Portal loading pages and inline loading states.
        </p>
        <label className="loop-toggle">
          <input
            type="checkbox"
            checked={loop}
            onChange={(e) => setLoop(e.target.checked)}
          />
          Loop forever (uncheck to play once and hold on the resting frame)
        </label>
      </header>

      <main>
        <section className="swatches">
          <div className="swatch swatch-light">
            <span className="swatch-label">Light background</span>
            <GenLayerSpinner size={120} theme="light" loop={loop} />
          </div>
          <div className="swatch swatch-dark">
            <span className="swatch-label">Dark background</span>
            <GenLayerSpinner size={120} theme="dark" loop={loop} />
          </div>
        </section>

        <section>
          <h2>Legibility at small sizes</h2>
          <div className="size-row swatch-light">
            {SIZES.map((size) => (
              <div key={size} className="size-cell">
                <GenLayerSpinner size={size} theme="light" loop={loop} />
                <span>{size}px</span>
              </div>
            ))}
          </div>
          <div className="size-row swatch-dark">
            {SIZES.map((size) => (
              <div key={size} className="size-cell">
                <GenLayerSpinner size={size} theme="dark" loop={loop} />
                <span>{size}px</span>
              </div>
            ))}
          </div>
        </section>

        <section>
          <h2>In context</h2>
          <div className="context-card swatch-light">
            <GenLayerSpinner size={28} theme="light" loop={loop} />
            <span>Loading validator consensus…</span>
          </div>
          <div className="context-card swatch-dark">
            <GenLayerSpinner size={28} theme="dark" loop={loop} />
            <span>Loading validator consensus…</span>
          </div>
        </section>

        <section>
          <h2>Usage</h2>
          <pre className="code-block">{`import { GenLayerSpinner } from "./components/GenLayerSpinner";

<GenLayerSpinner size={64} theme="auto" />`}</pre>
        </section>
      </main>
    </div>
  );
}

export default App;
