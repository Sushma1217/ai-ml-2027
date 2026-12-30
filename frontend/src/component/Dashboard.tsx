import { useState } from "react";
const API_BASE_URL = import.meta.env.VITE_API_BASE_URL;

interface Source {
  source_id: string | number;
  filename: string;
  page: number;
}

interface AskResponse {
  answer: string;
  sources?: Source[];
  detail?: unknown;
}

function Dashboard() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [sources, setSources] = useState<Source[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const askQuestion = async (event: any) => {
    event.preventDefault();
    if (!question.trim()) {
      setError("Please enter te question");
      return;
    }
    setLoading(true);
    setError("");
    setAnswer("");
    setSources([]);
    try {
      const response = await fetch(`${API_BASE_URL}/ask`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question: question.trim() }),
      });
      const data = (await response.json()) as AskResponse;
      if (!response.ok) {
        throw new Error(
          typeof data.detail === "string"
            ? data.detail
            : "Unable to process your question.",
        );
      }
      setAnswer(data.answer);
      setSources(data.sources || []);
    } catch (err: any) {
      setError(err.message || "Unable to connect to the server.");
    } finally {
      setLoading(false);
    }
  };
  return (
    <>
      <main className="app-container">
        <header className="app-header">
          <h1>Document Q&A Assistant</h1>
          <p>Ask questions and get answers from your PDF documents.</p>
        </header>

        <section className="question-section">
          <form onSubmit={askQuestion}>
            <label htmlFor="question">Your question</label>

            <textarea
              id="question"
              value={question}
              onChange={(event) => setQuestion(event.target.value)}
              placeholder="Ask something about your documents..."
              rows={3}
            />

            <button type="submit" disabled={loading}>
              {loading ? "Generating answer..." : "Ask question"}
            </button>
          </form>
        </section>

        {error && <div className="error-message">{error}</div>}

        {answer && (
          <section className="answer-section">
            <h2>Answer</h2>
            <p>{answer}</p>
          </section>
        )}

        {sources.length > 0 && (
          <section className="sources-section">
            <h2>Sources</h2>

            {sources.map((source) => (
              <div className="source-card" key={source.source_id}>
                <strong>{source.filename}</strong>
                <p>Page: {source.page}</p>
              </div>
            ))}
          </section>
        )}
      </main>
      );
    </>
  );
}

export default Dashboard;
