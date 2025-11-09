import React, { useState } from "react";
import axios from "axios";

const Chatbot = () => {
  const [messages, setMessages] = useState([
    { from: "bot", text: "👋 Hi! I’m your Tata Capital Loan Assistant. How can I help you today?" },
  ]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [selectedFile, setSelectedFile] = useState(null);

  // ==========================
  // 💬 Send user message to backend
  // ==========================
  const handleSend = async () => {
    if (!input.trim()) return;

    const newMessages = [...messages, { from: "user", text: input }];
    setMessages(newMessages);
    setLoading(true);

    try {
      // Prepare form data (FastAPI expects FormData)
      const formData = new FormData();
      formData.append("user_input", input);

      const res = await axios.post("http://127.0.0.1:8000/chat", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      setMessages([
        ...newMessages,
        { from: "bot", text: res.data.response || "⚠️ No response from server." },
      ]);
    } catch (err) {
      console.error("Chat API error:", err);
      setMessages([
        ...newMessages,
        { from: "bot", text: "⚠️ Error connecting to server." },
      ]);
    } finally {
      setLoading(false);
      setInput("");
    }
  };

  // ==========================
  // 📎 Handle salary slip upload
  // ==========================
  const handleFileUpload = async () => {
    if (!selectedFile) return;

    const formData = new FormData();
    formData.append("file", selectedFile);
    formData.append("customer_id", "CUST002"); // Temporary static ID; later use dynamic

    try {
      const res = await axios.post("http://127.0.0.1:8000/upload-salary-slip", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      setMessages((prev) => [
        ...prev,
        {
          from: "bot",
          text: res.data.agent_response || "✅ File uploaded successfully.",
        },
      ]);
    } catch (err) {
      console.error("Upload error:", err);
      setMessages((prev) => [
        ...prev,
        { from: "bot", text: "⚠️ Error uploading file." },
      ]);
    } finally {
      setSelectedFile(null);
    }
  };

  // Handle Enter key press
  const handleKeyDown = (e) => {
    if (e.key === "Enter") handleSend();
  };

  // ==========================
  // 🧠 Render UI
  // ==========================
  return (
    <div style={styles.container}>
      <div style={styles.chatWindow}>
        {messages.map((msg, index) => (
          <div
            key={index}
            style={{
              ...styles.message,
              alignSelf: msg.from === "user" ? "flex-end" : "flex-start",
              backgroundColor: msg.from === "user" ? "#DCF8C6" : "#E9E9EB",
            }}
          >
            {msg.text}
          </div>
        ))}
        {loading && (
          <div style={styles.loadingMsg}>⏳ Tata Capital Assistant is typing...</div>
        )}
      </div>

      {/* Input Area */}
      <div style={styles.inputArea}>
        <input
          type="text"
          value={input}
          placeholder="Type your message..."
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={handleKeyDown}
          style={styles.input}
        />
        <button onClick={handleSend} disabled={loading} style={styles.button}>
          Send
        </button>
      </div>

      {/* Upload Area */}
      <div style={styles.uploadArea}>
        <input
          type="file"
          accept=".pdf,.png,.jpg"
          onChange={(e) => setSelectedFile(e.target.files[0])}
          style={styles.fileInput}
        />
        <button
          onClick={handleFileUpload}
          disabled={!selectedFile}
          style={styles.uploadButton}
        >
          Upload Salary Slip
        </button>
      </div>
    </div>
  );
};

// 💅 Inline styles for clean UI
const styles = {
  container: {
    width: "100%",
    maxWidth: "500px",
    margin: "40px auto",
    display: "flex",
    flexDirection: "column",
    border: "1px solid #ccc",
    borderRadius: "12px",
    padding: "20px",
    backgroundColor: "#fff",
    boxShadow: "0 4px 8px rgba(0,0,0,0.1)",
  },
  chatWindow: {
    flexGrow: 1,
    overflowY: "auto",
    display: "flex",
    flexDirection: "column",
    gap: "8px",
    minHeight: "400px",
    padding: "10px",
  },
  message: {
    maxWidth: "75%",
    padding: "10px 14px",
    borderRadius: "12px",
    lineHeight: "1.4",
    fontSize: "15px",
  },
  loadingMsg: {
    fontStyle: "italic",
    color: "#777",
    fontSize: "14px",
    padding: "5px 0",
  },
  inputArea: {
    display: "flex",
    gap: "8px",
    marginTop: "10px",
  },
  input: {
    flexGrow: 1,
    padding: "10px",
    borderRadius: "8px",
    border: "1px solid #ccc",
    fontSize: "15px",
  },
  button: {
    backgroundColor: "#0088cc",
    color: "white",
    border: "none",
    borderRadius: "8px",
    padding: "10px 16px",
    cursor: "pointer",
    fontWeight: "bold",
  },
  uploadArea: {
    marginTop: "10px",
    display: "flex",
    gap: "8px",
    justifyContent: "center",
  },
  fileInput: {
    flex: 1,
    border: "1px solid #ccc",
    padding: "6px",
    borderRadius: "8px",
  },
  uploadButton: {
    backgroundColor: "#28a745",
    color: "white",
    border: "none",
    borderRadius: "8px",
    padding: "8px 14px",
    cursor: "pointer",
    fontWeight: "bold",
  },
};

export default Chatbot;
