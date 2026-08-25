from flask import Flask, request, jsonify
from crud import SimpleCRUD

app = Flask(__name__)
store = SimpleCRUD()


@app.route('/items', methods=['POST'])
def create_item():
    payload = request.get_json() or {}
    created = store.create(payload)
    return jsonify(created), 201


@app.route('/items', methods=['GET'])
def list_items():
    return jsonify(store.read())


@app.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = store.read(item_id)
    if item is None:
        return jsonify({"error": "not found"}), 404
    return jsonify(item)


@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    payload = request.get_json() or {}
    updated = store.update(item_id, payload)
    if updated is None:
        return jsonify({"error": "not found"}), 404
    return jsonify(updated)


@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    ok = store.delete(item_id)
    if not ok:
        return jsonify({"error": "not found"}), 404
    return '', 204


if __name__ == '__main__':
    app.run(debug=True)
