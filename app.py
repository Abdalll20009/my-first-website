
from flask import Flask, render_template, request
import random

app = Flask(__name__)

def get_random_numbers(max_num, amount):
    random_numbers = []

    num = 0
    while num < amount:
        random_numbers.append(random.randint(0, max_num))
        num += 1

    return random_numbers


@app.route("/", methods=["GET", "POST"])
def home():
    numbers = []

    if request.method == "POST":
        max_num = int(request.form["max_num"])
        amount = int(request.form["amount"])

        numbers = get_random_numbers(max_num, amount)

    return render_template("index.html", numbers=numbers)


if __name__ == "__main__":
    app.run(debug=True)
