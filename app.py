import logging
from flask import Flask, request, jsonify

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

log = logging.getLogger(__name__)

app = Flask(__name__)


employees = { "emp-101": 500, "emp-102": 100 }
items= { "itm-1":20,"itm-2":30 }
next_id = 1


@app.route("/orders", methods=["POST"])
def create_item():
    global next_id
    body = request.get_json(silent=True)

    emp_id=body.get("employeeId")
    orders=body.get("items")

    if emp_id not in employees:
        log.warning("employee does not exist")
        return jsonify({"error":"employee does not exist"}),400
    total=0
    for item in orders:
        item_id=item.get("id")
        item_qty=item.get("qty")

        if item_id not in items:
            log.warning("an item in the order does not exist")
            return jsonify({"error":"item does not exist"}),400
        item_price=items.get(item_id)

        total+=(int(item_qty)*item_price)
    

    if total > employees[emp_id] :
        log.warning("Wallet balance insufficient")
        return jsonify({"error":"wallet balance insufficient"}),400

    employees[emp_id]-=total

    log.info("Order placed")
    ordid=next_id
    next_id+=1
    return jsonify({"order_id":ordid,"total":total,"balance":employees[emp_id]}),201


@app.route('/wallet/<eid>',methods=['GET'])
def get_balance(eid):
    balance=employees.get(eid)
    if not balance:
        log.error("no such employee exists")
        return jsonify({"error":"no such employee exists"}),404
    
    return jsonify({"id":eid,"balance":balance}),200

        


    


if __name__ == "__main__":
    app.run(port=8080, debug=True)