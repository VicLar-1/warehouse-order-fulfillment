import os
from flask import Flask, render_template, request
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "local-development-only")


def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "warehouse_system")
    )


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/search", methods=["POST"])
def search():

    fields = {
        "product": request.form.get("product_name", "").strip(),
        "sku": request.form.get("sku", "").strip(),
        "warehouse": request.form.get("warehouse", "").strip(),
        "email": request.form.get("email", "").strip(),
        "status": request.form.get("status", "").strip()
    }

    sql = """
        SELECT
            p.product_name,
            p.sku,
            w.warehouse_name,
            i.quantity AS inventory_quantity,
            o.customer_name,
            o.customer_email,
            o.order_status,
            oi.quantity AS ordered_quantity

        FROM products p

        LEFT JOIN inventory i
            ON p.product_id = i.product_id

        LEFT JOIN warehouses w
            ON i.warehouse_id = w.warehouse_id

        LEFT JOIN order_items oi
            ON p.product_id = oi.product_id

        LEFT JOIN customer_orders o
            ON oi.order_id = o.order_id

        WHERE 1=1
    """

    conditions = []
    parameters = []

    search_columns = {
        "product": "p.product_name",
        "sku": "p.sku",
        "warehouse": "w.warehouse_name",
        "email": "o.customer_email",
        "status": "o.order_status"
    }

    for key, column in search_columns.items():
        if fields[key]:
            conditions.append(f" AND {column} LIKE %s")
            parameters.append(f"%{fields[key]}%")

    sql += "".join(conditions)

    results = []
    error = None

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        # Secure parameterized SELECT operation
        cursor.execute(sql, tuple(parameters))

        results = cursor.fetchall()

    except mysql.connector.Error:
        error = "Unable to retrieve records. Check database configuration."

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return render_template(
        "results.html",
        results=results,
        error=error,
        fields=fields,
        version="Secure Prepared Statements"
    )


if __name__ == "__main__":
    app.run(debug=False)
