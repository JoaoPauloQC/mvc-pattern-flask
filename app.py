from flask import Flask, render_template, url_for, request, make_response, redirect, jsonify, abort
import requests
import models

app = Flask(__name__)

model = models.UserModel()

admins = {"joao": "2708"}


@app.route("/usuarios",methods=["POST","GET"])
def index():
    
    users = model.getAll()
    if request.method == "POST":
        if request.form.get("delete"):
            email = request.form.get("delete")
            model.deleteByEmail(email)
        else:    
            name = request.form.get("name")
            email = request.form.get("email")
            model.create({"name":name,"email": email})
    return render_template("index.html",users=users)

@app.route("/",methods=["POST","GET"])
def login():
    if request.method == "POST":
        name = request.form.get("name")
        password = request.form.get("password")
        if (name in admins.keys() and admins.get(name) == password):
            return redirect(url_for("index",method="GET"))
    
    return render_template("login.html")

if __name__ == "__main__":
    app.run(debug=True)