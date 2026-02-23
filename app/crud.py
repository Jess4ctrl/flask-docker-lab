from pymongo import MongoClient
import os
from bson import ObjectId

def init_db():
    uri = os.environ.get('MONGO_URI', 'mongodb://host.docker.internal:27017')
    client = MongoClient(uri)
    return client["FlaskApp-Docker"]

def get_items(db):
    return [{"_id": str(doc['_id']), "name": doc['name']} for doc in db.items.find()]

def add_item(db, data):
    result = db.items.insert_one({"name": data['name']})
    return {"inserted_id": str(result.inserted_id)}

def delete_item(db, item_id):
    db.items.delete_one({'_id': ObjectId(item_id)})
    return {"status": "deleted"}