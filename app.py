from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Hello Docker</title>
    <style>
        body { font-family: Arial, sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); }
        .container { text-align: center; background: white; padding: 40px; border-radius: 10px; box-shadow: 0 10px 25px rgba(0,0,0,0.2); }
        h1 { color: #333; margin: 0; }
        p { color: #666; margin-top: 10px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>🐳 Hello from Docker!</h1>
        <p>Your Flask app is running successfully.</p>
    </div>
</body>
</html>"""
    return html

@app.route('/api/message')
def message():
    return {'message': 'Hello from Flask API!', 'status': 'success'}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)