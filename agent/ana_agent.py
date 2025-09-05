import requests, os, json
from jsonschema import validate

SCHEMA = {
  "type":"object",
  "properties":{
    "decision":{"type":"string","enum":["WAIT","SPEND"]},
    "max_amount_wei":{"type":"integer","minimum":0},
    "rationale":{"type":"string"}
  },
  "required":["decision","max_amount_wei","rationale"]
}

API=os.getenv("API_URL","http://127.0.0.1:8765")

def get_state():
  r = requests.get(f"{API}/state").json()
  if "available" not in r:
    return {"available":0}
  try:
    return {"available": int(r["available"])}
  except:
    return {"available": 0}

def decide(state):
  avail = state.get("available",0)
  if avail <= 0:
    out = {"decision":"WAIT","max_amount_wei":0,"rationale":"No margin today"}
  else:
    out = {"decision":"SPEND","max_amount_wei": avail//2, "rationale":"50% rule"}
  validate(out, SCHEMA)
  return out

if __name__ == "__main__":
  s = get_state()
  print("STATE:", s)
  print("DECISION:", decide(s))
