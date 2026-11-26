import logging
from flask import Flask, request, jsonify

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

log = logging.getLogger(__name__)

app = Flask(__name__)


class Item:
    def __init__(self, id, name, quantity):
        self.id = id
        self.name = name
        self.quantity = quantity

    def to_dict(self):
        return {"id": self.id, "name": self.name, "quantity": self.quantity}


items = {}
next_id = 1


@app.route("/items", methods=["POST"])
def create_item():
    global next_id
    body = request.get_json(silent=True)
    log.info("POST /items body=%s", body)

    if not body or "name" not in body or "quantity" not in body:
        log.warning("Bad request: %s", body)
        return jsonify({"error": "name and quantity are required"}), 400

    item = Item(next_id, body["name"], body["quantity"])
    items[item.id] = item
    next_id += 1

    log.info("Created item %s", item.id)
    return jsonify(item.to_dict()), 201


if __name__ == "__main__":
    app.run(port=8080, debug=True)