from flask import Flask, request, jsonify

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


# 3. POST (create) a new item
@app.route("/todos", methods=["POST"])
def create_item():
    data = request.get_json(silent=True)

    # Check that JSON was sent and contains "name"
    if not data or "name" not in data:
        return jsonify({"error": "The 'name' field is required"}), 400

    # Generate the next ID safely
    new_id = items[-1]["id"] + 1 if items else 1

    new_item = {
        "id": new_id,
        "name": data["name"],
        "description": data.get("description", ""),
    }
    items.append(new_item)
    return jsonify(new_item), 201


# 4. PUT (update) an existing item
@app.route("/todos/<int:item_id>", methods=["PUT"])
def update_item(item_id):
    item = next((item for item in items if item["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "JSON body is required"}), 400

    # Update fields if provided, otherwise keep existing values
    item["name"] = data.get("name", item["name"])
    item["description"] = data.get("description", item["description"])
    return jsonify(item), 200


# 5. DELETE an existing item
@app.route("/todos/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    item = next((item for item in items if item["id"] == item_id), None)
    if item is None:
        return jsonify({"error": "Item not found"}), 404

    items.remove(item)
    return jsonify({"message": "Item deleted", "item": item}), 200



@app.route("/linker")

def linker():
    return ""


if __name__ == "__main__":
    app.run(debug=True)