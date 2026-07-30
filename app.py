from flask import Flask, request, render_template

app = Flask(__name__)

# Dictionary to store registered users
users = {}

# Registration Page
@app.route('/', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        if email in users:
            return "User already exists! Please login."
        users[email] = {
            "name": name,
            "password": password
        }

        return render_template("success.html")

    return render_template("register.html")


# Login Page
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        if email in users and users[email]["password"] == password:
            return render_template("success.html",
                                   name=users[email]["name"])

        else:
            return "Invalid Email or Password"

    return render_template("login.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0")