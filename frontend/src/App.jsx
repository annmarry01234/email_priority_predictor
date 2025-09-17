import { useState } from "react";
import axios from "axios";

function App() {
  const [subject, setSubject] = useState("");
  const [body, setBody] = useState("");
  const [priority, setPriority] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const response = await axios.post("http://127.0.0.1:5000/predict", {
        subject,
        body,
      });
      // ✅ backend returns { "prediction": "High" }
      setPriority(response.data.prediction);
    } catch (error) {
      console.error("Backend error:", error);
      setPriority("Error connecting to backend");
    }
  };

  return (
    <div style={{ maxWidth: "600px", margin: "50px auto", fontFamily: "Arial" }}>
      <h1>Email Priority Classifier</h1>
      <form onSubmit={handleSubmit}>
        <div>
          <label>Subject</label>
          <input
            type="text"
            value={subject}
            onChange={(e) => setSubject(e.target.value)}
            style={{ width: "100%", padding: "8px", margin: "8px 0" }}
            required
          />
        </div>
        <div>
          <label>Body</label>
          <textarea
            value={body}
            onChange={(e) => setBody(e.target.value)}
            style={{ width: "100%", padding: "8px", margin: "8px 0", height: "120px" }}
            required
          />
        </div>
        <button
          type="submit"
          style={{ padding: "10px 20px", cursor: "pointer", marginTop: "10px" }}
        >
          Classify
        </button>
      </form>

      {priority && (
        <div style={{ marginTop: "20px", fontSize: "18px" }}>
          <strong>Predicted Priority:</strong> {priority}
        </div>
      )}
    </div>
  );
}

export default App;
