
from flask import Flask, render_template, request, jsonify

from agent import generate_answer
from order_client import get_order

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    question = data.get("question", "").strip()

    if not question:
        return jsonify({"error": "Please enter a question."}), 400

    order_context = None

    # Exercise 4: retrieve order information when A104 is requested
    if "A104" in question.upper():
        order_context = get_order("A104")

    result = generate_answer(
        question,
        order_context=order_context
    )

    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True, port=5001)