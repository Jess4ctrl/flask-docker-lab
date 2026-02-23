from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from crud import init_db, get_items, add_item, delete_item

app = Flask(__name__)
CORS(app)
db = init_db()

from auth import register_user, login_user

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    return jsonify(register_user(data))

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    return jsonify(login_user(data))

@app.route('/')
def home():
    return render_template('index.html')   # <-- changed this

@app.route('/items', methods=['GET'])
def read_items():
    return jsonify(get_items(db))

@app.route('/items', methods=['POST'])
def create_item():
    data = request.get_json()
    return jsonify(add_item(db, data))

@app.route('/items/<item_id>', methods=['DELETE'])
def delete_item_route(item_id):
    return jsonify(delete_item(db, item_id))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)