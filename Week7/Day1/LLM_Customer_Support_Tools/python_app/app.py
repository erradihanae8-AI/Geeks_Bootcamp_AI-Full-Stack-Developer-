
from flask import Flask, request, jsonify
from flask_cors import CORS

from memory import (
    init_db,
    create_conversation,
    save_message,
    load_conversation,
    ConversationNotFound
)

from llm_service import chat_with_assistant


app = Flask(__name__)
CORS(app)

# Initialize SQLite database
init_db()

# Demonstration identity
DEMO_OWNER_ID = "demo-user"


@app.route("/conversations", methods=["POST"])
def new_conversation():
    conversation_id = create_conversation(DEMO_OWNER_ID)

    return jsonify({
        "conversation_id": conversation_id
    }), 201


@app.route("/conversations/<conversation_id>", methods=["GET"])
def get_conversation(conversation_id):
    try:
        history = load_conversation(
            conversation_id,
            DEMO_OWNER_ID
        )

        return jsonify({
            "conversation_id": conversation_id,
            "messages": history
        })

    except ConversationNotFound:
        return jsonify({
            "error": "Conversation not found"
        }), 404


@app.route("/conversations/<conversation_id>/messages", methods=["POST"])
def send_message(conversation_id):
    data = request.get_json(silent=True) or {}
    user_message = data.get("message")

    if not isinstance(user_message, str) or not user_message.strip():
        return jsonify({
            "error": "Message is required"
        }), 400

    try:
        # Load previous conversation messages
        history = load_conversation(
            conversation_id,
            DEMO_OWNER_ID
        )

        # Save the current user message
        save_message(
            conversation_id,
            DEMO_OWNER_ID,
            "user",
            user_message.strip()
        )

        # Ask the agent using the previous history
        result = chat_with_assistant(
            user_message.strip(),
            history=history
        )

        answer = result["answer"]

        # Save assistant response
        save_message(
            conversation_id,
            DEMO_OWNER_ID,
            "assistant",
            answer
        )

        return jsonify({
            "conversation_id": conversation_id,
            "answer": answer,
            "status": result["status"],
            "model_calls": result["model_calls"],
            "tool_calls": result["tool_calls"]
        })

    except ConversationNotFound:
        return jsonify({
            "error": "Conversation not found"
        }), 404

    except Exception as error:
        return jsonify({
            "error": str(error)
        }), 500


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5001,
        debug=True
    )
