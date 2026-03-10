from flask import Flask, request, jsonify
import uuid


expenses = {}
app = Flask(__name__)
@app.route('/expenses', methods = ['POST'])
def add_expense():
                #storing expense in an id
    data = request.json       
    expense_id = str(uuid.uuid4())                     #requesting data from a server
    expenses[expense_id] = {                      #accessing the data 1{expense} by 1{id} ie expenses{id{expense(obj)}} using the id thus
        "name" :data["name"] ,
        "dsc" : data["dsc"],
        "budget_amount" : data["budget_amount"] ,
        "month" : data["month"] ,
    }
    return jsonify({"message ":  "Expense added successfully"}),201 #not fully explained i dont get the number 201

@app.route('/expenses' , methods = ['GET'])
def get_expense():
   return jsonify(expenses)
@app.route('/expenses/<expense_id>',methods = ['DELETE'])
def delete_expense(expense_id):
    if expense_id in expenses:
        del expenses[expense_id]
        return jsonify({"message": "Expense was deleted successfully"}) ,200
    else:
     return jsonify({"message" : "Expense was not found"}),404

if __name__ == '__main__':
    app.run(debug=True)




