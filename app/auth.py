from pymongo import MongoClient
import bcrypt
import os

def get_users_db():
    uri = os.environ.get('MONGO_URI', 'mongodb://host.docker.internal:27017')
    client = MongoClient(uri)
    return client["FlaskApp-Docker"]["users"]

def register_user(data):
    users = get_users_db()
    if users.find_one({"username": data["username"]}):
        return {"error": "User already exists"}
    hashed = bcrypt.hashpw(data["password"].encode('utf-8'), bcrypt.gensalt())
    users.insert_one({"username": data["username"], "password": hashed})
    return {"message": "User registered successfully"}

def login_user(data):
    users = get_users_db()
    user = users.find_one({"username": data["username"]})
    if not user:
        return {"error": "User not found"}
    if bcrypt.checkpw(data["password"].encode('utf-8'), user["password"]):
        return {"message": "Login successful"}
    return {"error": "Wrong password"}