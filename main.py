from decimal import Decimal, ROUND_HALF_UP
from fastapi import FastAPI
from pydantic import BaseModel, Field
app=FastAPI(title="Loan repayment engine")
D=Decimal
def money(x): return x.quantize(D("0.01"),rounding=ROUND_HALF_UP)
def principal(payment,annual_rate,months):
    r=annual_rate/D(1200)
    return money(payment*months if not r else payment*(1-(1+r)**(-months))/r)
class Quote(BaseModel):
    monthly_payment: Decimal=Field(gt=0,le=100000000,decimal_places=2)
    annual_rate: Decimal=Field(ge=0,le=100)
    months: int=Field(ge=1,le=600)
@app.post("/quote")
def quote(q:Quote):
    p=principal(q.monthly_payment,q.annual_rate,q.months); balance=p; rows=[]
    for month in range(1,q.months+1):
        interest=money(balance*q.annual_rate/D(1200)); paid=balance+interest if month==q.months else min(q.monthly_payment,balance+interest); capital=paid-interest; balance=money(balance-capital)
        rows.append(dict(month=month,payment=paid,interest=interest,principal=capital,balance=balance))
    return dict(principal=p,total_interest=sum(x['interest'] for x in rows),schedule=rows)
