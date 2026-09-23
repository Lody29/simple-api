from fastapi import FastAPI , HTTPException, status
import uuid
from pydantic import BaseModel


class ExpenseSchema(BaseModel):
  name: str
  dsc: str
  budget_amount: float
  month : str
app = FastAPI()
expenses = {}

@app.post('/expenses', status_code=status.HTTP_201_CREATED)
def add_expense(payload: ExpenseSchema):
                #storing expense in an id
    expense_id = str(uuid.uuid4())                     #requesting data from a server
    expenses[expense_id] = payload.model_dump()
    return {                      #accessing the data 1{expense} by 1{id} ie expenses{id{expense(obj)}} using the id thus
        "message" :"Expense added successfully",
        "id" : expense_id,
        "data" : expenses[expense_id]
    }
    

@app.get('/expenses' , status_code=status.HTTP_200_OK)
def get_expense():
   return expenses
@app.delete('/expenses/{expense_id}')
def delete_expense(expense_id: str):
    if expense_id in expenses:
        del expenses[expense_id]
        return ({"message": "Expense was deleted successfully"}) 
    else:
      raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail = "Expense was not found"
      )



