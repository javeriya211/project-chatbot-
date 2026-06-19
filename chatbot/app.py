
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def generate_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! 😊 How can I help you today?"
    elif "weather" in user_input:
        return "I can't check live weather, but you can try Google Weather for real-time updates."
    elif "recommend" in user_input:
        return "Sure! Tell me what you want recommendations for – movies, books, or something else."
    elif "movie" in user_input:
        return "Some popular movies are Inception, Interstellar, and The Shawshank Redemption."
    elif "bye" in user_input:
        return "Goodbye! 👋 Have a great day!"
    else:
        return "That's interesting! Tell me more 😊"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_message = data.get("message", "")
    response = generate_response(user_message)
    return jsonify({"reply": response})

if __name__ == "__main__":
    app.run(debug=True)
