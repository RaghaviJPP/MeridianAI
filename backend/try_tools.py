"""See a tool the way the model sees it, then check the FX rule twice (run from backend/):  uv run python try_tools.py"""
import requests

from agent.tools import validate_fx_hedge
from agent.tools import check_sanctions_list as t , get_vendor_credit_score as q, calculate_cross_border_tax as r, categorize_expense as s

print("name       :", validate_fx_hedge.name)
print("description:", validate_fx_hedge.description)
print("arguments  :", validate_fx_hedge.args)

live = requests.get("https://api.frankfurter.dev/v1/latest?base=EUR&symbols=JPY", timeout=10).json()["rates"]["JPY"]
print("\nlive rate  :", live)
for factor in (1.01, 1.07):
    print(validate_fx_hedge.invoke({"currency_pair": "EUR_JPY", "rate_used": round(live * factor, 2)}))

print(t.invoke({"vendor_name": "JSC Rosoboronexport"}))
print(q.invoke({"vendor_name": "Takumi Controls Europe B.V."}))
print(r.invoke({"amount": 480000, "origin": "JP", "destination": "DE"}))
print(s.invoke({'amount': 480000, 'item_description': 'Industrial PLC Controllers + HMI Panels'}))
