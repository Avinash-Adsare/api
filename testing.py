## put - update data
## delete - delete data

from fastapi import FastAPI
from pydantic import BaseModel ##pydantic is used for data validation

app = FastAPI()


user_db = {
    1:{"name":"sudhanshu","age":30},
    2:{"name":"amrendra","age":25},
    3:{"name":"mustafa","age":28}
}

##put method


class User(BaseModel):    ## for data validation.Pydantic class
    name:str
    age:int


@app.put("/user_db/data/v1/update/{user_id}")  # route
def user_update(user_id:int,user:User):
    if user_id in user_db:
        user_db[user_id] = user.dict()
        print(user_id)
        return {"message":"user updated successfully","user":user_db[user_id]}
    else:
        return {"message":"User not found"}
    

@app.delete("/user_db/data/v1/delete/{user_id}") ## route
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message":"User deleted"}
    else:
        return{"message":"user not found"}



 ## To hit api  - python -m uvicorn testing:app --reload