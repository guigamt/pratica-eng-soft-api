from flask import Flask, jsonify, request, abort

app = Flask(__name__)

# Hello World
@app.get("/hello")
def hello():
    return "Hello, World!"

# API REST simples
items = {}
next_id = 1

@app.get("/api/items")
def list_items():
    return jsonify(list(items.values()))

@app.post("/api/items")
def create_item():
    global next_id
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    if not name:
        return jsonify({"error": "Field 'name' is required"}), 400
    item = {"id": next_id, "name": name}
    items[next_id] = item
    next_id += 1
    return jsonify(item), 201

@app.get("/api/items/<int:item_id>")
def get_item(item_id: int):
    item = items.get(item_id)
    if not item:
        abort(404)
    return jsonify(item)

@app.put("/api/items/<int:item_id>")
def update_item(item_id: int):
    item = items.get(item_id)
    if not item:
        abort(404)
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    if not name:
        return jsonify({"error": "Field 'name' is required"}), 400
    item["name"] = name
    return jsonify(item)

@app.delete("/api/items/<int:item_id>")
def delete_item(item_id: int):
    item = items.pop(item_id, None)
    if not item:
        abort(404)
    return jsonify({"deleted": True})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
