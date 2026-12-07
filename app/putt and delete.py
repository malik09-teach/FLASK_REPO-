from flask import Flask ,render_template,redirect,request,url_for,jsonify

app=Flask(__name__)
# In-memory store for To-Do items
todos = {
    1: {"task": "Learn Flask routing", "done": True},
    2: {"task": "Implement PUT and DELETE", "done": False}
}
next_id = 3


@app.route("/")

def main():
    return "WELCOME TO THE  todo list  PAGE" 
    

@app.route ("/todos",methods=["GET"])


def get():
    return jsonify(todos),200


@app.route("/todos",methods=["POST"])

def create_todo():
    global next_id
    data=reques.get_json()

    if not data or 'task' not in data:
        return  jsonify({"error": "Missing 'task' field in JSON"}), 400

    todos[next_id]={

         "task":data["task"],
         "done":data.get("done",False)


    }             
    
    next_id +=1
    return  jsonify({"message": "Todo created successfully"}), 201
         
     
 

if __name__ == "__main__":
    app.run (debug= True)