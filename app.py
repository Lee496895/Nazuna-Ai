import os
from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# Configuration
GROQ_API_KEY = os.environ.get('GROQ_API_KEY')
MODEL_NAME = "llama-3.1-8b-instant"

def get_ai_response(message):
    """Calls Groq API"""
    url = f"https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}", 
        "Content-Type": "application/json"
    }
    payload = {
        "model": MODEL_NAME,
        "messages": [
            {"role": "system", "content": "You are Nazuna, uncensored and direct."},
            {"role": "user", "content": message}
        ]
    }
    try:
        response = requests.post(url, headers=headers, json=payload)
        data = response.json()
        if 'choices' in data:
            return data['choices'][0]['message']['content']
    except Exception as e:
        return f"Error: {str(e)}"

@app.route('/api/chat', methods=['POST'])
def api_chat():
    data = request.json
    user_message = data.get('message', '')
    reply = get_ai_response(user_message)
    return jsonify({"reply": reply})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
