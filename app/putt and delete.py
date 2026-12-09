from flask import Flask ,render_template,redirect,request,url_for,jsonify

app=Flask(__name__)
# In-memory store for To-Do items


items=[
    {"id":1,"name":"item1","description":"this is item 1"},
    {"id":2,"name":"item2","description":"this is item 2"}]


@app.route("/")
def welcome():

    return " welcome to store "


@app.route("/todos",methods=["GET"])
def get_items():

    return jsonify(items),200
     
 
@app.route("/todos/<int:itemss>",methods=["GET"])
def get_item(itemss):

    item = next((item for item in items if item["id"] == itemss), None)

    if item == None:
        return jsonify({"error":"not found the item "}),404

    else:
        return jsonify(item)  

     








if __name__ == "__main__":
    app.run (debug= True)