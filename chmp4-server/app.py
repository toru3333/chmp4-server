from flask import Flask, request, jsonify
import datetime
import os

app = Flask(__name__)

# Логи в консоль Render
@app.route('/chmp4.html', methods=['GET', 'POST'])
def activate():
    print(f"\n🎯 [{datetime.datetime.now()}] Запрос от приложения:")
    print(f"   Метод: {request.method}")
    print(f"   Параметры: {dict(request.args)}")
    
    if request.method == 'POST':
        print(f"   Тело: {request.get_data().decode()}")
    
    # Успешная активация
    return jsonify({
        "status": "active",
        "code": 200,
        "activated": True,
        "premium": True,
        "expire_date": "2099-12-31",
        "device_id": "render-activated",
        "server": "render.com"
    })

@app.route('/')
def home():
    return jsonify({"message": "CHMP4 Activation Server", "status": "running"})

@app.route('/<path:path>')
def catch_all(path):
    return jsonify({"status": "active", "path": path})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)