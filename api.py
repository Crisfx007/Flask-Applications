## Put and Delete also HTTP Verbs
## Working with APIs--JSON
from flask import Flask,jsonify,request

app= Flask(__name__)


#Initial data in my to-do list
items =[
    {"id":1,"name":"item1","description":"This is item1"},
    {"id":2,"name":"item2","description":"This is item2"}
]

@app.route('/')
def home():
    return "Welcome to the sample to-do List app"
## Retrieve all the items
@app.route('/items',methods=['GET'])
def get_items():
    return jsonify(items)

## get based on some id
@app.route('/items/<int:item_id>',methods=['GET'])
def get_item(item_id):
    item = next((item for item in items if item['id']==item_id),None)
    if item is None:
        return jsonify({"error":"item not found"})
    return jsonify(item)

## Post Method to create new task
@app.route('/items',methods=['POST'])
def create_item():
    if not request.json or not 'name' in request.json:
        return jsonify({"error":"item not found"})
    
    new_item = {
        "id":items[-1]['id'] +1 if items else 1,
        "name":request.json['name'],
        "description":request.json['description']
    }
    items.append(new_item)
    return jsonify(new_item)

## Put: We update an existing item using PUT method
@app.route('/items/<int:item_id>',methods=['PUT'])
def update_item(item_id):
    item = next((item for item in items if item['id']==item_id),None)
    if item is None:
        return jsonify({"error":"item not found"})
    item['name']=request.json.get('name',item['name'])
    item['description']=request.json.get('description',item['description'])
    return jsonify(item)

## DELETE : Delete an item
@app.route('/items/<int:item_id>',methods=['DELETE'])
def delete_item(item_id):
    global items
    items = [item for item in items if item['id']!= item_id]
    return jsonify({"result":"The item is deleted"})

if __name__=="__main__":
    app.run(debug=True)
