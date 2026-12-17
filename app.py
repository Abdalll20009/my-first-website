
from flask import Flask, render_template, request
import random

app = Flask(__name__)


def get_random_numbers(min_num, max_num, amount, unique):
    if unique:
        return random.sample(range(min_num, max_num + 1), amount)
    return [
        random.randint(min_num, max_num)
        for _ in range(amount)
    ]


@app.route("/", methods=["GET", "POST"])
def home():
    numbers = []
    error = ""
    min_num = 1
    max_num = 100
    amount = 10
    unique = False

    if request.method == "POST":
        try:
            min_num = int(request.form.get("min_num", 1))
            max_num = int(request.form.get("max_num", 100))
            amount = int(request.form.get("amount", 10))
            unique = request.form.get("unique") == "on"

            if min_num > max_num:
                error = "Minimum number must be less than or equal to maximum number."
            elif amount < 1 or amount > 100:
                error = "Choose an amount between 1 and 100."
            elif unique and amount > (max_num - min_num + 1):
                error = "There are not enough numbers in this range for unique results."
            else:
                numbers = get_random_numbers(
                    min_num, max_num, amount, unique
                )

        except (ValueError, TypeError):
            error = "Please enter valid whole numbers."

    return render_template(
        "index.html",
        numbers=numbers,
        error=error,
        min_num=min_num,
        max_num=max_num,
        amount=amount,
        unique=unique
    )


# Pool game
@app.route("/pool")
def pool():
    return render_template("pool.html")


# NUMERA PAY
@app.route("/pay")
def pay():
    return render_template("pay.html")


if __name__ == "__main__":
    app.run(debug=True)
