export default function App() {
  return (
    <main className="shell">
      <header className="topbar">
        <div>
          <p className="eyebrow">MARKET INTELLIGENCE PLATFORM</p>
          <h1>APEX TRADING AI</h1>
        </div>
        <span className="status"><i /> SYSTEM INITIALIZED</span>
      </header>
      <section className="intro">
        <p className="eyebrow">VERSION 1.0 · DEVELOPMENT</p>
        <h2>Research first. Execute manually.</h2>
        <p>
          The foundation is being assembled. Market feeds, options analytics,
          risk controls, and AI research modules will be added in staged releases.
        </p>
      </section>
      <section className="grid" aria-label="Platform modules">
        {[
          ["01", "Market Data", "Provider integration pending"],
          ["02", "Options Intelligence", "GEX · DEX · IV · Expected Move"],
          ["03", "Risk Engine", "Position sizing and exposure controls"],
          ["04", "AI Research", "Regime and signal evaluation"],
        ].map(([number, title, detail]) => (
          <article className="module" key={number}>
            <span>{number}</span>
            <h3>{title}</h3>
            <p>{detail}</p>
            <small>PLANNED</small>
          </article>
        ))}
      </section>
      <footer>Analytics and decision support only · No automated brokerage execution</footer>
    </main>
  );
}
