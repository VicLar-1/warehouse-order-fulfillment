from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def demonstration():

    example_input = ""
    unsafe_preview = ""
    safe_query = ""

    if request.method == "POST":

        example_input = request.form.get("product_name", "")

        # Display-only illustration.
        # Never execute this constructed SQL.
        unsafe_preview = (
            "SELECT * FROM products "
            "WHERE product_name LIKE '%"
            + example_input
            + "%'"
        )

        # The secure query keeps its SQL structure separate.
        safe_query = (
            "SELECT * FROM products "
            "WHERE product_name LIKE %s"
        )

    return render_template(
        "demo.html",
        example_input=example_input,
        unsafe_preview=unsafe_preview,
        safe_query=safe_query
    )


if __name__ == "__main__":
    app.run(port=5001, debug=False)
