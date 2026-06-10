from flask import Flask, render_template, request, redirect

app = Flask(__name__)

expenses = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form["title"]
        amount = float(request.form["amount"])
        category = request.form["category"]

        expenses.append({
            "title": title,
            "amount": amount,
            "category": category
        })

        return redirect("/")

    total = sum(item["amount"] for item in expenses)

    return render_template(
        "index.html",
        expenses=expenses,
        total=total
    )

if __name__ == "__main__":
    app.run(debug=True)
