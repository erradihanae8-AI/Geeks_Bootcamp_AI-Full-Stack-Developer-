
const API_URL = "http://127.0.0.1:5001";
const STORAGE_KEY = "customerSupportConversationId";

const chatMessages = document.getElementById("chatMessages");
const conversationIdElement = document.getElementById("conversationId");
const messageForm = document.getElementById("messageForm");
const messageInput = document.getElementById("messageInput");
const sendButton = document.getElementById("sendButton");
const statusMessage = document.getElementById("statusMessage");

let conversationId = null;


// Display messages in the chat
function displayMessages(messages) {
    chatMessages.innerHTML = "";

    if (messages.length === 0) {
        chatMessages.innerHTML =
            '<p class="loading">Start a new conversation!</p>';
        return;
    }

    messages.forEach(message => {
        const messageElement = document.createElement("div");

        messageElement.className = `message ${message.role}`;

        const roleElement = document.createElement("strong");
        roleElement.textContent =
            message.role === "user" ? "You" : "Assistant";

        const contentElement = document.createElement("div");

        // Use textContent to display messages safely
        contentElement.textContent = message.content;

        messageElement.appendChild(roleElement);
        messageElement.appendChild(contentElement);

        chatMessages.appendChild(messageElement);
    });

    chatMessages.scrollTop = chatMessages.scrollHeight;
}


// Create a new conversation
async function createConversation() {
    const response = await fetch(`${API_URL}/conversations`, {
        method: "POST"
    });

    if (!response.ok) {
        throw new Error("Could not create conversation.");
    }

    const data = await response.json();

    conversationId = data.conversation_id;

    localStorage.setItem(STORAGE_KEY, conversationId);

    conversationIdElement.textContent = conversationId;

    displayMessages([]);

    console.log("New conversation created:", conversationId);
}


// Load an existing conversation from Flask
async function loadConversation() {
    const response = await fetch(
        `${API_URL}/conversations/${conversationId}`
    );

    if (response.status === 404) {
        localStorage.removeItem(STORAGE_KEY);
        conversationId = null;
        await createConversation();
        return;
    }

    if (!response.ok) {
        throw new Error("Could not load conversation.");
    }

    const data = await response.json();

    conversationId = data.conversation_id;

    conversationIdElement.textContent = conversationId;

    displayMessages(data.messages);

    console.log("Conversation restored:", conversationId);
}


// Initialize the application
async function initializeChat() {
    try {
        statusMessage.textContent = "Loading conversation...";

        // Check whether a conversation ID is saved in localStorage
        conversationId = localStorage.getItem(STORAGE_KEY);

        if (conversationId) {
            // Restore the existing conversation
            await loadConversation();
        } else {
            // Create a new conversation
            await createConversation();
        }

        statusMessage.textContent = "Conversation ready.";

    } catch (error) {
        console.error(error);
        statusMessage.textContent = error.message;
    }
}


// Send a new message
messageForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const message = messageInput.value.trim();

    if (!message || !conversationId) {
        return;
    }

    sendButton.disabled = true;
    statusMessage.textContent = "Sending message...";

    try {
        const response = await fetch(
            `${API_URL}/conversations/${conversationId}/messages`,
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ message })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Message could not be sent.");
        }

        messageInput.value = "";

        // Reload the complete transcript from the server
        await loadConversation();

        statusMessage.textContent = "Message sent successfully.";

    } catch (error) {
        console.error(error);
        statusMessage.textContent = error.message;

    } finally {
        sendButton.disabled = false;
        messageInput.focus();
    }
});


// Start the application
initializeChat();
