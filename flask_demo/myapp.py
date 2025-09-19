from flask import Flask, render_template

app  = Flask(__name__)

@app.route("/") # Define the URL route for the home page
def index():
    return render_template("index.html")


@app.route("/about_me")
def about_me():
    return "I am an ugly dude lol"

@app.route("/user/<username>")
def show_user_profile(username):
    return render_template("user_profile.html", user=username)

api_data = [
    {
        "id": 1,
        "name": "Apple", 
        "description": "A fruit known for being crisp and swet."
    },
    {
        "id": 2,
        "name": "Banana",
        "description": "A yellow tropical rich in potasssium."
    },
    {
        "id": 3,
        "name": "Cherry",
        "description": "A small, round fruit that has a pit"
    }
]

@app.route("/items")
def show_all_items():
    return render_template("all_items.html", items=api_data)




if __name__ == "__main__": # python interpreter sets __name__ as a special button
    app.run(debug=True,)