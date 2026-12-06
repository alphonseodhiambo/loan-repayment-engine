from decimal import Decimal as D
from main import principal, quote, Quote
from fastapi.testclient import TestClient
from main import app
def test_zero(): assert principal(D(1000),D(0),12)==D(12000)
def test_schedule():
    x=quote(Quote(monthly_payment=10000,annual_rate=18,months=60)); assert x['schedule'][-1]['balance']==0; assert sum(r['principal'] for r in x['schedule'])==x['principal']
def test_validation(): assert TestClient(app).post('/quote',json={'monthly_payment':-1,'annual_rate':18,'months':60}).status_code==422
