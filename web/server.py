from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# 模拟 ChatService 调用
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    # TODO: 调用 ChatService 的登录逻辑
    return jsonify({"status": "success", "message": "Login successful"})

@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    # TODO: 调用 ChatService 的注册逻辑
    return jsonify({"status": "success", "message": "Registration successful"})

@app.route('/api/send_message', methods=['POST'])
def send_message():
    data = request.get_json()
    # TODO: 调用 ChatService 的发送消息逻辑
    return jsonify({"status": "success", "message": "Message sent"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)