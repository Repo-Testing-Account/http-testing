from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]

    print("\n========== LOGIN RECEIVED ==========")
    print(f"Username : {username}")
    print(f"Password : {password}")
    print("====================================\n")

    return f"""
    <h2>Login Received</h2>

    <p><b>Username:</b> {username}</p>

    <p><b>Password:</b> {password}</p>

    <hr>

    <h3>This is intentionally insecure!</h3>

    <p>Anyone capturing HTTP traffic can read these values.</p>

    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
