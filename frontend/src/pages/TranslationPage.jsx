import React, { useState } from 'react';
import toast from 'react-hot-toast';
import { useAuth } from '../contexts/AuthContext';

function TranslationPage() {
  const { user } = useAuth();
  const [text, setText] = useState('');
  const [translated, setTranslated] = useState('');
  const [sourceLang, setSourceLang] = useState('en');
  const [targetLang, setTargetLang] = useState('hi');
  const [loading, setLoading] = useState(false);

  const handleTranslate = async () => {
    if (!text.trim()) {
      toast.error('Please enter some text to translate');
      return;
    }

    setLoading(true);
    try {
      const response = await fetch(`${process.env.REACT_APP_API_URL}/api/translate/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Authorization: `Bearer ${localStorage.getItem('token') || ''}`
        },
        body: JSON.stringify({
          text,
          source_lang: sourceLang,
          target_lang: targetLang
        })
      });

      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Translation failed');
      setTranslated(data.translated);
      toast.success('Translation successful!');
    } catch (err) {
      toast.error(err.message || 'Error translating text');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col items-center justify-center p-6">
      <h1 className="text-3xl font-semibold mb-4 text-gray-800 dark:text-gray-100">
        🌐 Translate Research Summaries
      </h1>

      <div className="w-full max-w-3xl bg-white dark:bg-gray-800 shadow-md rounded-2xl p-6 space-y-4">
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Enter text or summary to translate..."
          rows={6}
          className="w-full p-3 border rounded-lg bg-gray-50 dark:bg-gray-700 text-gray-900 dark:text-gray-100"
        />

        <div className="flex gap-4 justify-between">
          <div className="flex flex-col">
            <label className="text-sm font-medium mb-1 text-gray-700 dark:text-gray-300">
              Source Language
            </label>
            <select
              value={sourceLang}
              onChange={(e) => setSourceLang(e.target.value)}
              className="p-2 border rounded-md bg-gray-100 dark:bg-gray-700 text-gray-900 dark:text-gray-100"
            >
              <option value="en">English</option>
              <option value="hi">Hindi</option>
              <option value="te">Telugu</option>
              <option value="ta">Tamil</option>
              <option value="bn">Bengali</option>
            </select>
          </div>

          <div className="flex flex-col">
            <label className="text-sm font-medium mb-1 text-gray-700 dark:text-gray-300">
              Target Language
            </label>
            <select
              value={targetLang}
              onChange={(e) => setTargetLang(e.target.value)}
              className="p-2 border rounded-md bg-gray-100 dark:bg-gray-700 text-gray-900 dark:text-gray-100"
            >
              <option value="hi">Hindi</option>
              <option value="te">Telugu</option>
              <option value="ta">Tamil</option>
              <option value="bn">Bengali</option>
              <option value="ml">Malayalam</option>
            </select>
          </div>
        </div>

        <button
          onClick={handleTranslate}
          disabled={loading}
          className="px-6 py-2 bg-blue-600 text-white font-semibold rounded-lg hover:bg-blue-700 disabled:opacity-50"
        >
          {loading ? 'Translating...' : 'Translate'}
        </button>

        {translated && (
          <div className="mt-6">
            <h2 className="text-xl font-semibold mb-2 text-gray-700 dark:text-gray-200">Translated Text:</h2>
            <p className="p-3 bg-gray-100 dark:bg-gray-700 rounded-lg text-gray-900 dark:text-gray-100">
              {translated}
            </p>
          </div>
        )}
      </div>
    </div>
  );
}

export default TranslationPage;
