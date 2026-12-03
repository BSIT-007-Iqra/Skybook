from fastapi import FastAPI

app = FastAPI(title="SkyBook")

FLIGHTS = [
    {"id": 1, "from": "LHE", "to": "DXB", "price": 220},
    {"id": 2, "from": "ISB", "to": "JED", "price": 310},
]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/flights")
def flights():
    return FLIGHTS
