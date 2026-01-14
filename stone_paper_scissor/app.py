from flask import Flask, render_template, request
import random

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def game():
    user = computer = result = None

    if request.method == "POST":
        user_choice = request.form.get("choice")

        yourdic = {"s": -1, "p": 1, "c": 0}
        revdic = {-1: "Stone", 1: "Paper", 0: "Scissor"}


        you = yourdic[user_choice]

        computer_val = random.choice([-1, 1, 0])

        if computer_val == you:
            result = "Draw"
        elif (computer_val == -1 and you == 1) or \
             (computer_val == 1 and you == 0) or \
             (computer_val == 0 and you == -1):
            result = "You Win"
        else:
            result = "You Lose"

        user = revdic[you]
        computer = revdic[computer_val]

    return render_template(
        "index.html",
        user=user,
        computer=computer,
        result=result
    )

if __name__ == "__main__":
    app.run(debug=True)


