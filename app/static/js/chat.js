
const chatForm = document.getElementById("chatForm");

if (chatForm) {
    const chatInput = document.getElementById("chatInput");
    const chatMessages = document.getElementById("chatMessages");
    const sendButton = document.getElementById("sendButton");
    const clearChatBtn = document.getElementById("clearChatBtn");

    let conversation = [];

    // Display a message in the chat
    function addMessage(text, type) {
        const row = document.createElement("div");
        row.className = `message-row ${type}-row`;

        const avatar = document.createElement("div");
        avatar.className = "message-avatar";
        avatar.textContent = type === "assistant" ? "✦" : "You";

        const bubble = document.createElement("div");
        bubble.className = "message-bubble";
        bubble.textContent = text;

        row.append(avatar, bubble);
        chatMessages.appendChild(row);

        chatMessages.scrollTop = chatMessages.scrollHeight;

        return bubble;
    }

    // Load previously saved messages
    function loadPreviousMessages() {
        const savedMessages = document.querySelectorAll(
            ".saved-chat-message"
        );

        savedMessages.forEach(item => {
            const role = item.dataset.role;
            const content = item.dataset.content;

            if (
                !["user", "assistant"].includes(role) ||
                !content
            ) {
                return;
            }

            addMessage(content, role);

            conversation.push({
                role: role,
                content: content
            });
        });

        conversation = conversation.slice(-10);
    }

    // Send a message to the AI
    async function sendMessage(message) {
        message = message.trim();

        if (!message || sendButton.disabled) return;

        addMessage(message, "user");

        chatInput.value = "";
        sendButton.disabled = true;

        const waitingBubble = addMessage(
            "Thinking...",
            "assistant"
        );

        try {
            const response = await fetch("/api/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    message: message,
                    history: conversation
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(
                    data.error || "Unable to get a response."
                );
            }

            waitingBubble.textContent = data.reply;

            conversation.push(
                { role: "user", content: message },
                { role: "assistant", content: data.reply }
            );

            conversation = conversation.slice(-10);

        } catch (error) {
            waitingBubble.textContent = error.message;

        } finally {
            sendButton.disabled = false;
            chatInput.focus();
            chatMessages.scrollTop = chatMessages.scrollHeight;
        }
    }

    // Delete the logged-in student's chat history
    if (clearChatBtn) {
        clearChatBtn.addEventListener("click", async () => {
            const confirmed = confirm(
                "Are you sure you want to permanently delete your chat history?"
            );

            if (!confirmed) return;

            clearChatBtn.disabled = true;

            try {
                const response = await fetch("/api/chat/clear", {
                    method: "POST"
                });

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(
                        data.error || "Could not delete chat history."
                    );
                }

                conversation = [];

                // Remove old messages but keep the welcome message
                chatMessages.querySelectorAll(
                    ".message-row"
                ).forEach(row => row.remove());

                addMessage(
                    `Hi! 👋 I'm your CareerPilot assistant. Ask me about career options, subjects, courses or study paths. What would you like help with today?`,
                    "assistant"
                );

                alert("Your chat history has been deleted.");

            } catch (error) {
                alert(error.message);

            } finally {
                clearChatBtn.disabled = false;
            }
        });
    }

    // Load saved messages when the page opens
    loadPreviousMessages();

    // Handle chat form submission
    chatForm.addEventListener("submit", function (event) {
        event.preventDefault();
        sendMessage(chatInput.value);
    });

    // Handle suggested questions
    document.querySelectorAll(".suggestion-btn").forEach(button => {
        button.addEventListener("click", () => {
            sendMessage(button.dataset.question);
        });
    });
}
