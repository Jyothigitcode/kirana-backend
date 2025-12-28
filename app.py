from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from bson.objectid import ObjectId
from config import MONGO_URI
from datetime import datetime

app = Flask(__name__)
CORS(app)

client = MongoClient(MONGO_URI)
db = client["kirana_store"]
items = db["items"]

@app.route("/items", methods=["GET"])
def get_items():
    data = []
    for item in items.find():
        item["_id"] = str(item["_id"])
        data.append(item)
    return jsonify(data)

@app.route("/items", methods=["POST"])
def add_item():
    item = {
        "name": request.json["name"],
        "price": request.json["price"],
        "quantity": "1 kg",
        "updatedAt": datetime.utcnow()
    }
    items.insert_one(item)
    return jsonify({"message": "Item added"})

@app.route("/items/<id>", methods=["PUT"])
def update_item(id):
    items.update_one(
        {"_id": ObjectId(id)},
        {"$set": request.json}
    )
    return jsonify({"message": "Item updated"})

@app.route("/items/<id>", methods=["DELETE"])
def delete_item(id):
    items.delete_one({"_id": ObjectId(id)})
    return jsonify({"message": "Item deleted"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
