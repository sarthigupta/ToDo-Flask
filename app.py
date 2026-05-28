from flask import Flask, render_template, render_template_string, url_for, request, session,redirect
app = Flask(__name__)
app.secret_key = 'sarthi123'  # Required for session management
USERNAME = None
PASSWORD = None
todos = []   #List to store todo items

def hasSpecialCharacter(username):
    for ch in username:
        if not ch.isalnum():
            return True
    return False

#register
#login
#dashboard yaha pr todos honge including 4 function add update delete get


#Register Funciton
@app.route("/", methods = ["GET", "POST"])
def register():
    global USERNAME, PASSWORD
    if request.method == "POST":
        USERNAME = request.form["USERNAME"]
        PASSWORD = request.form["PASSWORD"]

        if not hasSpecialCharacter(USERNAME):
            return render_template("register.html",error = "Username should consist of special characters")
        return redirect(url_for("login"))
    return render_template("register.html")

#Login Function
@app.route("/login",methods = ["GET", "POST"] )
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            session["user"] = username
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html",error = "Invalid Username or Password")
    return render_template("login.html")

#Logout function
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


#Dashboard Function
@app.route("/dashboard", methods =["GET", "POST"])
def dashboard():
    if "user" not in session:
        return render_template("login.html", error = "Please Login to access the dashboard")
    if todos:
        return render_template("dashboard.html", todos = todos)
    
    return render_template("dashboard.html", error = "No todos found. Please add some todos.", todos = todos)

#Add Function
@app.route("/dashboard/add", methods = ["GET","POST"])
def add_todo():
    if "user" not in session:
        return render_template("login.html", error = "Please Login to access the dashboard")
    # Logic to add a todo item
    if request.method == "POST":
        todo_item = request.form["todo_item"]
        if todo_item:
            todos.append(todo_item)
            return redirect(url_for("dashboard"))
        else: 
            return render_template("dashboard.html", error = "Todo item cannot be empty", todos = todos)

    return render_template("add.html")


#Update Function

@app.route("/dashboard/update", methods = ["GET", "POST"])
def update_todo():
    if "user" not in session:
        return render_template("login.html", error = "Please Login to access the dashboard")
    # Logic to update a todo item
    
    if request.method == "POST":
        index = int(request.form["index"])
        todo = request.form["todo"]
        if index >= 0 and index < len(todos):
            todos[index] = todo
            return redirect(url_for("dashboard"))
        else:
            return render_template("dashboard.html", error = "Invalid index. Please provide a valid index.", todos = todos)

    return render_template("update.html")


@app.route("/dashboard/delete", methods = ["GET", "POST"])
def delete_todo():
    if "user" not in session:
        return render_template("login.html", error = "Please Login to access the dashboard")
    # Logic to delete a todo item
    if request.method == "POST":
        index = int(request.form["index"])
        if index >= 0 and index < len(todos):
            todos.pop(index)
            return redirect(url_for("dashboard"))
        else:
            return render_template("dashboard.html", error = "Invalid index. Please provide a valid index.", todos = todos)

    return render_template("delete.html")


if __name__ == "__main__":    
    app.run(debug=True)







