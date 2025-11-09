import React from "react";

export default function QuizDisplay({ quizData }) {
  if (!quizData) return null;

  return (
    <div className="max-w-4xl mx-auto mt-10 p-6 bg-white rounded-3xl shadow-2xl border border-gray-200">
      <h2 className="text-4xl font-extrabold text-center text-blue-700 mb-6">
        🧠 AI Wiki Quiz
      </h2>

      {/* Summary Section */}
      <div className="mb-8">
        <h3 className="text-2xl font-semibold text-gray-800 mb-2">📘 Summary</h3>
        <p className="text-gray-700 leading-relaxed">{quizData.summary}</p>
      </div>

      {/* Questions Section */}
      <div>
        <h3 className="text-2xl font-semibold text-gray-800 mb-4">❓ Questions</h3>
        <div className="space-y-6">
          {quizData.questions.map((q, i) => (
            <div
              key={i}
              className="p-5 rounded-2xl bg-gradient-to-br from-blue-50 to-white border border-blue-200 shadow-sm hover:shadow-lg transition-shadow"
            >
              <p className="font-semibold text-gray-900 mb-3 text-lg">
                {i + 1}. {q.question}
              </p>
              <ul className="space-y-2">
                {q.options.map((opt, j) => (
                  <li
                    key={j}
                    className="p-2 rounded-lg border border-gray-200 hover:bg-blue-100 cursor-pointer transition"
                  >
                    {opt}
                  </li>
                ))}
              </ul>
              <p className="mt-3 text-green-600 font-bold">
                ✅ Correct Answer: {q.answer}
              </p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
