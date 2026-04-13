from flask import Flask, request, redirect, url_for

app = Flask(__name__)
app.secret_key = "libas_final_secret"

users = {}
cart = []

products = [
    {"id": 1, "name": "Red Kurti", "price": 200},
    {"id": 2, "name": "Blue Gown", "price": 550},
    {"id": 3, "name": "Green Kurti", "price": 300},
    {"id": 4, "name": "Black Gown", "price": 600},
]

# ---------------- HOME ----------------
@app.route("/")
def home():
    total = sum(i["price"] for i in cart)

    html = """
<!DOCTYPE html>
<html>
<head>
<title>Libas Collection</title>

<style>
body{
margin:0;
font-family:Arial;
background:linear-gradient(135deg,#ffecd2,#fcb69f);
}

.header{
background:linear-gradient(90deg,#000,#444);
color:white;
padding:15px;
text-align:center;
font-size:24px;
letter-spacing:2px;
}

.container{
display:flex;
flex-wrap:wrap;
justify-content:center;
padding:20px;
}

.card{
background:white;
width:220px;
margin:15px;
padding:15px;
border-radius:15px;
text-align:center;
box-shadow:0 10px 20px rgba(0,0,0,0.2);
transition:0.3s;
}

.card:hover{
transform:scale(1.08);
}

.price{
color:green;
font-weight:bold;
}

button{
width:100%;
padding:10px;
margin-top:5px;
border:none;
border-radius:8px;
cursor:pointer;
}

.add{background:#000;color:white;}
.buy{background:green;color:white;}

.cart{
position:fixed;
right:20px;
top:80px;
background:white;
padding:15px;
width:220px;
border-radius:15px;
box-shadow:0 10px 20px rgba(0,0,0,0.3);
}

.login{
position:fixed;
top:10px;
right:10px;
background:red;
color:white;
padding:8px 12px;
border-radius:8px;
text-decoration:none;
}
</style>
</head>

<body>

<div class="header">🛍 LIBAS COLLECTION PRO STORE</div>

<a href="/login" class="login">Login / Signup</a>

<div class="container">
"""

    for p in products:
        html += f"""
        <div class="card">
            <h3>{p['name']}</h3>
            <p class="price">₹{p['price']}</p>
            <a href="/add/{p['id']}"><button class="add">Add to Cart</button></a>
        </div>
        """

    html += f"""
</div>

<div class="cart">
<h3>🛒 CART</h3>
<p>Items: {len(cart)}</p>
<p><b>Total: ₹{total}</b></p>
<a href="/checkout"><button class="buy">Checkout</button></a>
</div>

</body>
</html>
"""
    return html


# ---------------- ADD TO CART ----------------
@app.route("/add/<int:pid>")
def add(pid):
    for p in products:
        if p["id"] == pid:
            cart.append(p)
    return redirect("/")


# ---------------- CHECKOUT ----------------
@app.route("/checkout")
def checkout():
    total = sum(i["price"] for i in cart)

    return f"""
<h1 style='text-align:center;margin-top:100px;'>💳 Checkout Page</h1>
<h2 style='text-align:center'>Total Amount: ₹{total}</h2>

<form action="/success" method="POST" style="text-align:center">
<button style="padding:10px 20px;background:green;color:white;border:none;border-radius:10px;">
Pay Now
</button>
</form>
"""


# ---------------- PAYMENT SUCCESS ----------------
@app.route("/success", methods=["POST"])
def success():
    cart.clear()
    return """
<h1 style='text-align:center;margin-top:100px;color:green;'>🎉 Payment Successful!</h1>
<a href="/" style="display:block;text-align:center;">Go Home</a>
"""


# ---------------- LOGIN / SIGNUP ----------------
@app.route("/login", methods=["GET","POST"])
def login():
    if request.method == "POST":
        u = request.form["user"]
        p = request.form["pass"]
        users[u] = p
        return redirect("/")

    return """
<!DOCTYPE html>
<html>
<head>
<title>Login</title>

<style>
body{
margin:0;
font-family:Arial;
background:linear-gradient(135deg,#a18cd1,#fbc2eb);
display:flex;
justify-content:center;
align-items:center;
height:100vh;
}

.box{
background:white;
padding:30px;
border-radius:15px;
width:300px;
text-align:center;
box-shadow:0 10px 20px rgba(0,0,0,0.3);
}

input{
width:90%;
padding:10px;
margin:8px;
border-radius:8px;
border:1px solid #ccc;
}

button{
width:100%;
padding:10px;
background:black;
color:white;
border:none;
border-radius:8px;
}
</style>
</head>

<body>

<div class="box">
<h2>🔐 Login / Signup</h2>

<form method="POST">
<input name="user" placeholder="Username" required>
<input name="pass" type="password" placeholder="Password" required>
<button>Submit</button>
</form>

</div>

</body>
</html>
"""


# ---------------- RUN (RENDER SAFE) ----------------
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)