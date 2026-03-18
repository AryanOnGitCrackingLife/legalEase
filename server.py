from flask import Flask, request, jsonify
from flask_cors import CORS
from google import genai
from google.genai import types

app = Flask(__name__)
CORS(app)

@app.route('/api/chat', methods=['POST'])
def chat():
    # Grab the API key sent from your frontend settings panel
    api_key = request.headers.get("x-api-key")
    if not api_key:
        return jsonify({"error": {"message": "API key missing"}}), 400

    frontend_data = request.json
    
    try:
        # 1. Initialize the official Google GenAI client
        client = genai.Client(api_key=api_key)
        
        # 2. Format the messages
        contents = []
        for msg in frontend_data.get("messages", []):
            role = "model" if msg["role"] == "assistant" else "user"
            contents.append({"role": role, "parts": [{"text": msg["content"]}]})
            
        # 3. Set up the system instructions
        config = types.GenerateContentConfig(
            system_instruction=frontend_data.get("system", "")
        )
        
        # 4. Call Gemini 2.5 Flash
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=contents,
            config=config
        )
        
        # 5. Send the text back to your frontend
        return jsonify({"content": [{"text": response.text}]}), 200

    except Exception as e:
        print(f"Error calling Gemini: {str(e)}")
        # Send a 500 error back to the frontend so it shows up in the chat UI
        return jsonify({"error": {"message": str(e)}}), 500

if __name__ == '__main__':
    print("Starting LegalEase Proxy Server (Powered by Official Gemini SDK)...")
    app.run(port=5000)