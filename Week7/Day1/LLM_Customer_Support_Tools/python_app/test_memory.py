
from memory import (
    init_db,
    create_conversation,
    save_message,
    load_conversation,
    ConversationNotFound
)

# Initialize SQLite
init_db()

# Create a conversation
conversation_id = create_conversation("owner-a")

# Save messages
save_message(
    conversation_id,
    "owner-a",
    "user",
    "My order number is A104."
)

save_message(
    conversation_id,
    "owner-a",
    "assistant",
    "Thank you. How can I help you with order A104?"
)

# Load conversation
history = load_conversation(conversation_id, "owner-a")

print("Conversation ID:", conversation_id)
print("History:", history)

# Test ownership
try:
    load_conversation(conversation_id, "owner-b")
except ConversationNotFound:
    print("Access denied through the ownership query.")
