from flask import request, jsonify
from decimal import Decimal

@app.route('/api/products', methods=['POST'])
def create_product():
    data = request.json

    try:
        # basic validation
        if not data.get('name') or not data.get('sku'):
            return jsonify({"error": "Missing required fields"}), 400

        # check duplicate SKU
        existing = Product.query.filter_by(sku=data['sku']).first()
        if existing:
            return jsonify({"error": "SKU already exists"}), 400

        price = Decimal(str(data.get('price', 0)))

        product = Product(
            name=data['name'],
            sku=data['sku'],
            price=price
        )
        db.session.add(product)
        db.session.flush()

        inventory = Inventory(
            product_id=product.id,
            warehouse_id=data.get('warehouse_id'),
            quantity=data.get('initial_quantity', 0)
        )
        db.session.add(inventory)

        db.session.commit()

        return jsonify({
            "message": "Product created",
            "product_id": product.id
        })

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
