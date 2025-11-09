import React, { useState } from "react";

export default function App() {
  const [url, setUrl] = useState("");
  const [quiz, setQuiz] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const generate = async () => {
    if (!url.trim()) {
      setError("Please paste a Wikipedia URL.");
      return;
    }
    setError("");
    setLoading(true);
    setQuiz(null);
    try {
      const res = await fetch("http://127.0.0.1:8000/generate_quiz", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url }),
      });
      if (!res.ok) throw new Error("Request failed");
      const data = await res.json();
      setQuiz(data);
    } catch (e) {
      setError("Failed to generate. Try again.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen w-full flex items-center justify-center bg-gradient-to-br from-indigo-100 via-purple-100 to-pink-100 p-6">
      <div className="w-full max-w-3xl bg-white/80 backdrop-blur-lg border border-white/60 shadow-xl rounded-3xl p-8 animate-fadeIn">
        {/* Header */}
        <div className="text-center mb-8">
          <img
            src="https://cdn-icons-png.flaticon.com/512/6165/6165450.png"
            alt="AI"
            className="w-20 h-20 mx-auto mb-3"
          />
          <h1 className="text-3xl font-extrabold bg-gradient-to-r from-indigo-600 to-pink-600 bg-clip-text text-transparent">
            AI Wiki Quiz Generator
          </h1>
          <p className="text-sm text-gray-600 mt-1">
            Turn any Wikipedia article into a quiz instantly ⚡
          </p>
        </div>

        {/* URL + Button */}
        <div className="flex gap-3 mb-5">
          <input
            type="url"
            placeholder="Paste Wikipedia URL…"
            value={url}
            onChange={(e) => setUrl(e.target.value)}
            className="flex-1 rounded-2xl border border-gray-300 bg-white px-4 py-3 shadow-inner outline-none focus:ring-2 focus:ring-indigo-400"
          />
          <button
            onClick={generate}
            disabled={loading}
            className="rounded-2xl px-6 py-3 font-semibold text-white bg-gradient-to-r from-indigo-500 to-pink-500 shadow-md hover:opacity-95 disabled:opacity-60"
          >
            {loading ? "Generating…" : "Generate"}
          </button>
        </div>

        {error && (
          <p className="text-center text-red-600 text-sm mb-4">{error}</p>
        )}

        {/* Loader */}
        {loading && (
          <div className="py-10 flex justify-center">
            <div className="w-10 h-10 border-4 border-indigo-400 border-t-transparent rounded-full animate-spin"></div>
          </div>
        )}

        {/* Output */}
        {quiz && !loading && (
          <div className="space-y-8">
            {/* Title */}
            <h2 className="text-2xl font-bold text-center text-indigo-700">
              {quiz.title}
            </h2>

            {/* Summary */}
            <section className="bg-white border border-gray-200 rounded-2xl shadow p-5">
              <h3 className="font-semibold text-gray-900 mb-2">📄 Summary</h3>
              <p className="text-gray-700 text-justify leading-relaxed">
                {quiz.quiz_data.summary}
              </p>
            </section>

            {/* Questions */}
            <section className="space-y-5">
              {quiz.quiz_data.questions.map((q, i) => (
                <div
                  key={i}
                  className="bg-white border border-gray-200 rounded-2xl shadow p-5"
                >
                  <p className="font-medium text-gray-900 mb-3">
                    {i + 1}. {q.question}
                  </p>
                  <ul className="space-y-2">
                    {q.options.map((opt, j) => (
                      <li
                        key={j}
                        className={`px-4 py-2 rounded-lg border text-gray-700 ${
                          opt === q.answer
                            ? "bg-green-100 border-green-300"
                            : "border-gray-200 hover:bg-gray-50"
                        }`}
                      >
                        {opt}
                      </li>
                    ))}
                  </ul>
                  <p className="text-green-700 text-sm mt-3">
                    ✅ Correct Answer: {q.answer}
                  </p>
                </div>
              ))}
            </section>
          </div>
        )}
      </div>
    </div>
  );
}
