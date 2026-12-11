from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# In-memory store for To-Do items
items = [
    {"id": 1, "name": "item1", "description": "this is item 1"},
    {"id": 2, "name": "item2", "description": "this is item 2"},
]


@app.route("/")
def welcome():
    return "Welcome to store"


# 1. GET all items
@app.route("/todos", methods=["GET"])
def get_items():
    return jsonify(items), 200


# 2. GET a single item by ID
@app.route("/todos/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = next((item for item in items if item["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item), 200



@app.route("/todos", methods=["POST"])
def post_item():
    data = request.get_json(silent=True)
    if not data or "name" not in data:
        return jsonify({"error": "The 'name' field is required"}), 400

    new_id = items[-1]["id"] + 1 if items else 1
    new_item = {
        "id": new_id,
        "name": data["name"],
        "description": data.get("description", ""),
    }

    items.append(new_item)
    return jsonify(new_item), 201


if __name__ == "__main__":
    app.run(debug=True)