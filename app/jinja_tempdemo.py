from flask import Flask,render_template,request
app=Flask(__name__)
@app.route("/")
def showfirst():
    return f"welcome to the page of the main page you can check your marks in the status page "


@app.route("/status0/<score>")
def stat1(score):
 

    return f"hello mr your marks is " + score




@app.route("/status1/<int:score>")
def stat2(score):
 

    return f"hello mr your marks is " + str(score)




@app.route("/status3/<int:score>")
def stat3(score):
    res=""
    if score> 50: 
        res="pass"

    else :
        res="Fail"

    return f"hello mr your result  is : {res} and marks :{score}" 



@app.route("/status5/<int:score>")
def stat4(score):
    if score >= 50:  # Fixed boundary condition
        res = "Pass"
    else:
        res = "Fail"

    return render_template("results.html", results=res)


if __name__ == "__main__":
    app.run(debug=True)




