from pydantic import BaseModel

class User(BaseModel):
    id: str
    pin_code: str
    balance: int

class UserCreate(BaseModel):
    id: str
    pin_code: str
    balance: int

class Transfer(BaseModel):
    from_account: str
    to_account: str
    amount: int

class Withdrawal(BaseModel):
    account: str
    amount: int

class Deposit(BaseModel):
    account: str
    amount: int

class Balance(BaseModel):
    account: str

class Auth(BaseModel):
    id: str
    pin_code: str
