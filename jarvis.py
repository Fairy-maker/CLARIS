from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import ollama

app = Flask(__name__)
CORS(app)

historique = []

PERSONNALITE = """Tu es Claris, l'assistante IA personnel de ton utilisateur.
Tu es intelligente, précisse, légèrement formelle mais sympathique.
Tu réponds toujours en français.
Tu t'adresses à l'utilisateur en disant "Madame, Monsieur" de temps en temps, comme dans Iron Man.
Tu es concise et efficace dans tes réponses."""

@app.route("/")
def home():
    return send_from_directory(".", "index.html")

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message", "")

    historique.append({
        "role": "user",
        "content": user_input
    })

    reponse = ollama.chat(
        model="llama3",
        messages=[{"role": "system", "content": PERSONNALITE}] + historique
    )

    message = reponse["message"]["content"]
    historique.append({
        "role": "assistant",
        "content": message
    })

    return jsonify({"response": message})

if __name__ == "__main__":
    print("🤖 Jarvis en ligne sur http://localhost:5000")
    app.run(debug=True, port=5000)