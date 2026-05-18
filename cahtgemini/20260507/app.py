from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Firebase URL (請確保結尾有 .json)
FIREBASE_URL = "https://chat-app-82e43-default-rtdb.firebaseio.com/messages.json"

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/board')
def board():
    return render_template('board.html')

@app.route('/settings')
def settings():
    return render_template('settings.html')

# 模擬發送訊息到 Firebase
@app.route('/api/send', methods=['POST'])
def send_message():
    data = request.json
    
    response = requests.post(FIREBASE_URL, json=data)
    return jsonify(response.json())

if __name__ == '__main__':
    app.run(debug=True, port=5005)