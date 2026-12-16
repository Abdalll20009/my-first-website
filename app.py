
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

    if request.method == "POST":
        try:
            min_num = int(request.form["min_num"])
            max_num = int(request.form["max_num"])
            amount = int(request.form["amount"])
            unique = request.form.get("unique") == "on"

            if min_num > max_num:
                error = "Start number must be smaller than end number."

            elif amount < 1 or amount > 100:
                error = "Choose between 1 and 100 numbers."

            elif unique and amount > (max_num - min_num + 1):
                error = "Not enough numbers in this range for unique results."

            else:
                numbers = get_random_numbers(
                    min_num, max_num, amount, unique
                )

        except (ValueError, KeyError):
            error = "Please enter valid numbers."

    return render_template(
        "index.html",
        numbers=numbers,
        error=error
    )


if __name__ == "__main__":
    app.run(debug=True)
