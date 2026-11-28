from flask import Flask


app=Flask(__name__)


@app.route("/")
def welcome():
    return "HELLO WELCOME HERE TO THE  FIRST APP USING FLASK and will continue and will cover all the impoetant toopics .....!! "   

@app.route("/index")

def index():

    return "this is index page"
    



if __name__=="__main__":

  app.run(debug=True)  