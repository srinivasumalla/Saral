import React, { useState } from "react";

const LANGUAGES = [
  { code: "en", label: "English" },
  { code: "hi", label: "Hindi" },
  { code: "te", label: "Telugu" },
  { code: "ta", label: "Tamil" },
  { code: "bn", label: "Bengali" },
  // add as required
];

export default function LanguageSelector({ text, onTranslated }) {
  const [target, setTarget] = useState("hi");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const translate = async () => {
    setLoading(true);
    setError(null);
    try {
      const res = await fetch("/api/translate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, source_lang: "auto", target_lang: target })
      });
      if (!res.ok) {
        const err = await res.json();
        throw new Error(err.detail || "Translation failed");
      }
      const data = await res.json();
      onTranslated(data.translated_text);
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="language-selector">
      <select value={target} onChange={(e) => setTarget(e.target.value)}>
        {LANGUAGES.map(l => <option key={l.code} value={l.code}>{l.label}</option>)}
      </select>
      <button onClick={translate} disabled={loading || !text}>
        {loading ? "Translating…" : "Translate"}
      </button>
      {error && <div className="error">{error}</div>}
    </div>
  );
}
