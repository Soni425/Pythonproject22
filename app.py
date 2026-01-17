from flask import Flask, render_template,  request, redirect, url_for
import uuid
from db import get_db_connection

app = Flask(__name__)

# Home page: show orders
@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT orderid, customer_name, mobileno, order_date
        FROM orders_master
    """)
    orders = cursor.fetchall()

    orders_with_items = []

    for order in orders:
        cursor.execute("""
            SELECT 
                IFNULL(SUM(quantity), 0) AS total_items,
                IFNULL(SUM(quantity * price_per_unit), 0) AS total_price
            FROM order_items
            WHERE orderid = %s
        """, (order['orderid'],))

        total = cursor.fetchone()

        orders_with_items.append({
            'orderid': order['orderid'],
            'customer_name': order['customer_name'],
            'mobileno': order['mobileno'],
            'order_date': order['order_date'],
            'total_items': total['total_items'],
            'total_price': total['total_price']
        })

    conn.close()
    return render_template('index.html', orders=orders_with_items)




# Delete order
@app.route('/delete_order/<int:orderid>')
def delete_order(orderid):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "DELETE FROM order_items WHERE orderid = %s",
            (orderid,)
        )
        cursor.execute(
            "DELETE FROM orders_master WHERE orderid = %s",
            (orderid,)
        )
        conn.commit()

    except Exception as e:
        conn.rollback()
        return f"Error deleting order: {e}"

    finally:
        conn.close()

    return redirect(url_for('index'))



#order end here ( index page )


# start here ( manage page)
@app.route('/manage_product', methods=['GET', 'POST'])
def manage_product():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        productid = request.form.get('productid')
        productname = request.form['productname']
        price_per_unit = request.form['price_per_unit']
        quantity = request.form['quantity']

        if productid:
            cursor.execute("""
                UPDATE product
                SET productname = %s, price_per_unit = %s, quantity = %s
                WHERE productid = %s
            """, (productname, price_per_unit, quantity, productid))
        else:
            cursor.execute("""
                INSERT INTO product (productname, price_per_unit, quantity)
                VALUES (%s, %s, %s)
            """, (productname, price_per_unit, quantity))

        conn.commit()

    cursor.execute("SELECT productid, productname, price_per_unit, quantity FROM product")
    products = cursor.fetchall()

    conn.close()
    return render_template('manage_product.html', products=products)



#ends here manage product page 

# start of manage product delete code 

@app.route('/delete_product/<int:productid>')
def delete_product(productid):
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "DELETE FROM product WHERE productid = %s",
            (productid,)
        )
        conn.commit()
    except Exception as e:
        conn.rollback()
        return f"Error deleting product: {e}"
    finally:
        conn.close()

    return redirect(url_for('manage_product'))



# end of manage product delete code 

 # new order page metod (order page )
# New Order page (GET + POST)
# New Order page (GET + POST)
@app.route('/new_order', methods=['GET', 'POST'])
def new_order():
    if request.method == 'POST':
        customer_name = request.form['customer_name']
        mobileno = request.form['mobileno']
        product_ids = request.form.getlist('productid[]')
        quantities = request.form.getlist('quantity[]')

        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)

            cursor.execute("""
                INSERT INTO orders_master (customer_name, mobileno, order_date)
                VALUES (%s, %s, NOW())
            """, (customer_name, mobileno))

            orderid = cursor.lastrowid

            for productid, quantity in zip(product_ids, quantities):
                cursor.execute(
                    "SELECT price_per_unit FROM product WHERE productid = %s",
                    (productid,)
                )
                price = cursor.fetchone()['price_per_unit']

                cursor.execute("""
                    INSERT INTO order_items (orderid, productid, quantity, price_per_unit)
                    VALUES (%s, %s, %s, %s)
                """, (orderid, productid, quantity, price))

            conn.commit()
            conn.close()
            return redirect(url_for('index'))

        except Exception as e:
            return f"Error: {e}"

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT productid, productname, price_per_unit FROM product")
    products = cursor.fetchall()
    conn.close()

    return render_template('new_order.html', products=products)



# Helper function to get product price based on productid
def get_product_price(productid):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT price_per_unit FROM product WHERE productid = %s", (productid,))
    price = cursor.fetchone()

    conn.close()
    if price:
        return price[0]  # Return the price
    return 0  # Default value if no price is found

#start of ediyt [edit / new_order]

@app.route('/edit_order/<int:orderid>', methods=['GET', 'POST'])
def edit_order(orderid):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == 'POST':
        customer_name = request.form['customer_name']
        mobileno = request.form['mobileno']
        product_ids = request.form.getlist('productid[]')
        quantities = request.form.getlist('quantity[]')

        try:
            cursor.execute("""
                UPDATE orders_master
                SET customer_name = %s, mobileno = %s
                WHERE orderid = %s
            """, (customer_name, mobileno, orderid))

            cursor.execute(
                "DELETE FROM order_items WHERE orderid = %s",
                (orderid,)
            )

            for productid, quantity in zip(product_ids, quantities):
                cursor.execute(
                    "SELECT price_per_unit FROM product WHERE productid = %s",
                    (productid,)
                )
                price = cursor.fetchone()['price_per_unit']

                cursor.execute("""
                    INSERT INTO order_items
                    (orderid, productid, quantity, price_per_unit)
                    VALUES (%s, %s, %s, %s)
                """, (orderid, productid, quantity, price))

            conn.commit()
            conn.close()
            return redirect(url_for('index'))

        except Exception as e:
            conn.rollback()
            return f"Error updating order: {e}"

    # GET
    cursor.execute("""
        SELECT om.orderid, om.customer_name, om.mobileno,
               oi.productid, oi.quantity
        FROM orders_master om
        JOIN order_items oi ON om.orderid = oi.orderid
        WHERE om.orderid = %s
    """, (orderid,))
    order = cursor.fetchall()

    cursor.execute("SELECT productid, productname, price_per_unit FROM product")
    products = cursor.fetchall()

    conn.close()
    return render_template('new_order.html', products=products, order=order)






# end of ediyt [edit / new_order]








if __name__ == '__main__':
    app.run(debug=True)
