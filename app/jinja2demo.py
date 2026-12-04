from flask import Flask,render_template,request
app= Flask(__name__)


@app.route("/")
def welcome ():
    return f"hello mr write the dynamic FLask api"


@app.route("/checker/<int:marks>")
def checker(marks):
    res=""
    if marks<=52:
        res="FAIL"

    else:
        res="PASS"    



    resultss=  {"score":marks,"results":res}


    return render_template("checker.html",results=resultss)  






if __name__ == "__main__":
    app.run(debug= True )   

