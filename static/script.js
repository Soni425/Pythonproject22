
/*<!DOCTYPE html>
<html lang="en">
<head>
    <title>Grocery Management</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>

<div class="container mt-4">

    <h2 class="text-center mb-4">Grocery Management</h2>

    <!-- Buttons -->
    <div class="d-flex justify-content-center gap-3 mb-4">
        <a href="/manage_product" class="btn btn-primary">Manage Product</a>
        <a href="/new_order" class="btn btn-success">New Order</a>
    </div>

    <!-- Orders Table -->
    <h4>Recent Orders</h4>

    <table class="table table-bordered table-striped mt-3">
        <thead class="table-dark">
            <tr>
                <th>Date</th>
                <th>Order ID</th>
                <th>Customer Name</th>
                <th>Total Cost</th>
            </tr>
        </thead>
        <tbody>
            {% for order in orders %}
            <tr>
                <td>{{ order.order_date }}</td>
                <td>{{ order.orderid }}</td>
                <td>{{ order.customer_name }}</td>
                <td>₹ {{ order.total_cost }}</td>
            </tr>
            {% endfor %}
        </tbody>
    </table>

</div>

</body>
*/



/*    code edit page

# New Order page (GET + POST)
@app.route('/new_order', methods=['GET', 'POST'])
def new_order():
    orderid = request.args.get('orderid')  # for editing
    conn = get_db_connection()
    cursor = conn.cursor()

    # Fetch products
    cursor.execute("SELECT productid, productname, price_per_unit FROM product")
    products = cursor.fetchall()

    # If POST: save order (new or edited)
    if request.method == 'POST':
        form_orderid = request.form.get('orderid')
        productid = request.form['productid']
        quantity = int(request.form['quantity'])
        customer_name = request.form['customer_name']
        mobileno = request.form['mobileno']

        # Get price per unit
        cursor.execute("SELECT price_per_unit FROM product WHERE productid = ?", productid)
        price = cursor.fetchone().price_per_unit

        if form_orderid:  # Edit existing order
            cursor.execute("""
                UPDATE orders
                SET productid=?, quantity=?, price_per_unit=?, customer_name=?, mobileno=?
                WHERE orderid=?
            """, productid, quantity, price, customer_name, mobileno, form_orderid)
        else:  # New order
            cursor.execute("""
                INSERT INTO orders (productid, quantity, price_per_unit, customer_name, mobileno, order_date)
                VALUES (?, ?, ?, ?, ?, GETDATE())
            """, productid, quantity, price, customer_name, mobileno)

        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    # GET: If editing, fetch order details
    order_data = None
    if orderid:
        cursor.execute("SELECT * FROM orders WHERE orderid = ?", orderid)
        order_data = cursor.fetchone()

    conn.close()
    return render_template('new_order.html', products=products, order=order_data)*/
    /*
    old code
    @app.route('/new_order', methods=['GET', 'POST'])
def new_order():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Fetch products for dropdown
    cursor.execute("SELECT productid, productname, price_per_unit FROM product")
    products = cursor.fetchall()

    if request.method == 'POST':
        productid = request.form['productid']
        quantity = int(request.form['quantity'])
        customer_name = request.form['customer_name']
        mobileno = request.form['mobileno']

        # Get product price
        cursor.execute(
            "SELECT price_per_unit FROM product WHERE productid = ?",
            productid
        )
        price = cursor.fetchone().price_per_unit

        # Insert order
        cursor.execute("""
            INSERT INTO orders 
            (productid, quantity, price_per_unit, customer_name, mobileno, order_date)
            VALUES (?, ?, ?, ?, ?, GETDATE())
        """, productid, quantity, price, customer_name, mobileno)

        conn.commit()
        conn.close()

        return redirect(url_for('index'))

    conn.close()
    return render_template('new_order.html', products=products)


     */
    /* 
    old htnl page
    
    <!DOCTYPE html>
<html>
<head>
    <title>New Order</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>

<div class="container mt-4">
    <h3 class="text-center mb-4">New Order</h3>

    <form method="POST">
        
        <div class="mb-3">
            <label class="form-label">Product</label>
            <select name="productid" class="form-select" required>
                <option value="">Select Product</option>
                {% for p in products %}
                <option value="{{ p.productid }}">
                    {{ p.productname }} - ₹{{ p.price_per_unit }}
                </option>
                {% endfor %}
            </select>
        </div>

        <div class="mb-3">
            <label class="form-label">Quantity</label>
            <input type="number" name="quantity" class="form-control" required>
        </div>

        <div class="mb-3">
            <label class="form-label">Customer Name</label>
            <input type="text" name="customer_name" class="form-control" required>
        </div>

        <div class="mb-3">
            <label class="form-label">Mobile No</label>
            <input type="text" name="mobileno" class="form-control" required>
        </div>

        <button type="submit" class="btn btn-success">Place Order</button>
        <a href="/" class="btn btn-secondary">Back</a>

    </form>
</div>

</body>
</html>
*/