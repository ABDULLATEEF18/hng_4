 
from flask import Flask, request, jsonify
from agent_logic import process_user_message

app = Flask(__name__)

@app.route("/a2a/agent", methods=["POST"])
def telex_agent():
    try:
        data = request.get_json()
        user_text = data.get("text", "")
        user_id = data.get("user", {}).get("id", "unknown")
        
        if not user_text.strip():
            return jsonify({
                "response_type": "text",
                "text": "👋 Hello! Please send me a valid message."
            })
        
        reply = process_user_message(user_text)
        
        return jsonify({
            "response_type": "text",
            "text": reply
        })
    
    except Exception as e:
        print("Error:", e)
        return jsonify({
            "response_type": "text",
            "text": "⚠️ Sorry, an internal error occurred. Please try again."
        })

@app.route("/health")
def health():
    return jsonify({"status": "ok", "message": "Agent running fine!"})

if __name__ == "__main__":
    app.run(debug=True, port=5000)

