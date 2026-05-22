from flask import Flask,render_template,request,redirect,session
import pymysql

app=Flask(__name__)
app.secret_key="cloudshop"

db=pymysql.connect(
host="ecommercedb.cla22yweq8u5.ap-south-1.rds.amazonaws.com",
user="admin",
password="admin123",
database="ecommercedb"
)

@app.route("/")
def home():

    cursor=db.cursor()

    cursor.execute(
        "SELECT * FROM products"
    )

    products=cursor.fetchall()

    return render_template(
        "index.html",
        products=products
    )


@app.route("/register",methods=["GET","POST"])
def register():

    if request.method=="POST":

        username=request.form["username"]
        email=request.form["email"]
        password=request.form["password"]

        cursor=db.cursor()

        cursor.execute(

        """

        INSERT INTO users
        (
        username,
        email,
        password,
        role
        )

        VALUES(%s,%s,%s,%s)

        """,

        (
        username,
        email,
        password,
        "user"
        )

        )

        db.commit()

        return redirect("/login")

    return render_template(
        "register.html"
    )


@app.route("/login",methods=["GET","POST"])
def login():

    if request.method=="POST":

        email=request.form["email"]
        password=request.form["password"]

        cursor=db.cursor()

        cursor.execute(

        """

        SELECT * FROM users

        WHERE email=%s

        AND password=%s

        """,

        (
        email,
        password
        )

        )

        user=cursor.fetchone()

        if user:

            session["user_id"]=user[0]

            return redirect("/")

    return render_template(
        "login.html"
    )


@app.route("/cart/<int:id>")
def addcart(id):

    if "user_id" not in session:
        return redirect("/login")

    cursor=db.cursor()

    cursor.execute(

    """

    INSERT INTO cart
    (
    user_id,
    product_id,
    quantity
    )

    VALUES(%s,%s,%s)

    """,

    (
    session["user_id"],
    id,
    1
    )

    )

    db.commit()

    return redirect("/viewcart")


@app.route("/viewcart")
def viewcart():

    if "user_id" not in session:
        return redirect("/login")

    cursor=db.cursor()

    cursor.execute(

    """

    SELECT

    cart.id,
    products.name,
    products.price,
    cart.quantity,
    products.image

    FROM cart

    JOIN products

    ON cart.product_id=products.id

    WHERE cart.user_id=%s

    """,

    (
    session["user_id"],
    )

    )

    cart=cursor.fetchall()

    return render_template(
        "cart.html",
        cart=cart
    )


@app.route("/payment")
def payment():

    return render_template(
        "payment.html"
    )


@app.route("/success")
def success():

    return render_template(
        "success.html"
    )


if __name__=="__main__":

    app.run(
    host="0.0.0.0",
    port=5000
    )
