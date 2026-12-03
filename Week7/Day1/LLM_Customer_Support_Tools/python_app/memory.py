
import sqlite3
import uuid
from pathlib import Path
from datetime import datetime, timezone


# SQLite database stored permanently on disk
DB_PATH = Path(__file__).with_name("memory.db")


class ConversationNotFound(Exception):
    """Raised when a conversation does not exist or is not owned by the user."""
    pass


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    """Create the database tables if they do not exist."""

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id TEXT PRIMARY KEY,
                owner_id TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id TEXT NOT NULL,
                role TEXT NOT NULL,
                content TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (conversation_id)
                    REFERENCES conversations(id)
            )
        """)


def create_conversation(owner_id):
    """Create a new conversation for a specific owner."""

    conversation_id = str(uuid.uuid4())

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO conversations (id, owner_id, created_at)
            VALUES (?, ?, ?)
            """,
            (
                conversation_id,
                owner_id,
                datetime.now(timezone.utc).isoformat()
            )
        )

    return conversation_id


def load_conversation(conversation_id, owner_id):
    """Load messages only if the conversation belongs to the owner."""

    with get_connection() as connection:

        conversation = connection.execute(
            """
            SELECT id FROM conversations
            WHERE id = ? AND owner_id = ?
            """,
            (conversation_id, owner_id)
        ).fetchone()

        if conversation is None:
            raise ConversationNotFound(
                "Conversation not found or access denied."
            )

        messages = connection.execute(
            """
            SELECT role, content
            FROM messages
            WHERE conversation_id = ?
            ORDER BY id ASC
            """,
            (conversation_id,)
        ).fetchall()

    return [
        {
            "role": message["role"],
            "content": message["content"]
        }
        for message in messages
    ]


def save_message(conversation_id, owner_id, role, content):
    """Save a message after verifying conversation ownership."""

    if role not in ("user", "assistant"):
        raise ValueError("Invalid message role.")

    with get_connection() as connection:

        conversation = connection.execute(
            """
            SELECT id FROM conversations
            WHERE id = ? AND owner_id = ?
            """,
            (conversation_id, owner_id)
        ).fetchone()

        if conversation is None:
            raise ConversationNotFound(
                "Conversation not found or access denied."
            )

        connection.execute(
            """
            INSERT INTO messages (
                conversation_id, role, content, created_at
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                conversation_id,
                role,
                content,
                datetime.now(timezone.utc).isoformat()
            )
        )
