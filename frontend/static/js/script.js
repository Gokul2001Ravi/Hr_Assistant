document.getElementById("chat-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const query = document.getElementById("user-query").value;
    if (!query.trim()) return;

    const chatBox = document.getElementById("chat-box");

    // Display user message
    const userMsg = document.createElement("div");
    userMsg.classList.add("message", "user");
    userMsg.textContent = `🧑‍💻 You: ${query}`;
    chatBox.appendChild(userMsg);

    // Scroll down
    chatBox.scrollTop = chatBox.scrollHeight;

    // Send to backend
    const res = await fetch("/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({ query }),
    });
    const data = await res.json();

    // Display bot response
    const botMsg = document.createElement("div");
    botMsg.classList.add("message", "bot");
    botMsg.textContent = `🤖 Bot: ${data.response}`;
    chatBox.appendChild(botMsg);

    chatBox.scrollTop = chatBox.scrollHeight;
    document.getElementById("user-query").value = "";
});
