async function sendMessage() {
    const userInput = document.getElementById("user-input").value.trim();
    if (userInput === "") return;

    const chatBox = document.getElementById("chat-box");

    chatBox.innerHTML += `<div><b>You:</b> ${userInput}</div>`;

    const response = await fetch("/get", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: userInput }),
    });

    const data = await response.json();
    chatBox.innerHTML += `<div><b>MediBot:</b> ${data.response}</div>`;
    chatBox.scrollTop = chatBox.scrollHeight;

    document.getElementById("user-input").value = "";
}
