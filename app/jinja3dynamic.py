from flask import Flask, render_template, request, url_for, redirect

app = Flask(__name__)


@app.route("/")
def welcome():
    return "hello check your result by marks "


@app.route("/checker/<int:score>")
def checker(score):
    res = "PASS" if score >= 50 else "FAIL"
    return render_template("resltsss.html", results=res, score=score)


@app.route("/selectionform", methods=["POST", "GET"])
def selectionform():
    if request.method == "POST":
        sc = float(request.form["sci"])
        la = float(request.form["la"])
        diff = float(request.form["diff"])
        ds = float(request.form["ds"])
        resultss = int((sc + la + diff + ds) / 4)
        return redirect(url_for("checker", score=resultss))
    return render_template("rslts.html")


if __name__ == "__main__":
    app.run(debug=True)
