from fastapi import FastAPI, HTTPException, status
from models import User, UserCreate, Transfer, Withdrawal, Deposit, Balance, Auth

app = FastAPI()

# In-memory database
db = {
    "Hanif": User(id="Hanif", pin_code="1111", balance=50000),
    "Faizan": User(id="Faizan", pin_code="2222", balance=20000),
    "Ali zeeshan": User(id="Ali zeeshan", pin_code="3333", balance=10000),
}

# In-memory session management
sessions = {}

@app.get("/")
def read_root():
    return {"message": "Welcome to the Bank App"}

@app.post("/register", status_code=status.HTTP_201_CREATED)
def register(user: UserCreate):
    if user.id in db:
        raise HTTPException(status_code=400, detail="User already exists")
    db[user.id] = User(**user.dict())
    return {"message": f"User {user.id} created successfully"}

@app.post("/auth")
def auth(auth: Auth):
    if auth.id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    if db[auth.id].pin_code != auth.pin_code:
        raise HTTPException(status_code=401, detail="Invalid PIN")
    sessions[auth.id] = True
    return {"message": f"User {auth.id} authenticated successfully"}

@app.post("/logout")
def logout(user_id: str):
    if user_id not in sessions:
        raise HTTPException(status_code=404, detail="User not logged in")
    del sessions[user_id]
    return {"message": f"User {user_id} logged out successfully"}

@app.get("/balance/{account}")
def get_balance(account: str):
    if account not in db:
        raise HTTPException(status_code=404, detail="User not found")
    if account not in sessions:
        raise HTTPException(status_code=401, detail="User not authenticated")
    return {"account": account, "balance": db[account].balance}

@app.post("/transfer")
def transfer(transfer: Transfer):
    if transfer.from_account not in db:
        raise HTTPException(status_code=404, detail="Sender not found")
    if transfer.to_account not in db:
        raise HTTPException(status_code=404, detail="Receiver not found")
    if transfer.from_account not in sessions:
        raise HTTPException(status_code=401, detail="Sender not authenticated")
    if db[transfer.from_account].balance < transfer.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")
    db[transfer.from_account].balance -= transfer.amount
    db[transfer.to_account].balance += transfer.amount
    return {
        "message": "Transfer successful",
        "from_account": transfer.from_account,
        "to_account": transfer.to_account,
        "amount": transfer.amount,
    }

@app.post("/withdraw")
def withdraw(withdrawal: Withdrawal):
    if withdrawal.account not in db:
        raise HTTPException(status_code=404, detail="User not found")
    if withdrawal.account not in sessions:
        raise HTTPException(status_code=401, detail="User not authenticated")
    if db[withdrawal.account].balance < withdrawal.amount:
        raise HTTPException(status_code=400, detail="Insufficient balance")
    db[withdrawal.account].balance -= withdrawal.amount
    return {
        "message": "Withdrawal successful",
        "account": withdrawal.account,
        "amount": withdrawal.amount,
    }

@app.post("/deposit")
def deposit(deposit: Deposit):
    if deposit.account not in db:
        raise HTTPException(status_code=404, detail="User not found")
    db[deposit.account].balance += deposit.amount
    return {
        "message": "Deposit successful",
        "account": deposit.account,
        "amount": deposit.amount,
    }