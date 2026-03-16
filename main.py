from fastapi import FastAPI

app = FastAPI()

nodes = [
    {"id": "frontend", "type": "service"},
    {"id": "checkout-service", "type": "service"},
    {"id": "payments-api", "type": "service"},
    {"id": "payments-db", "type": "database"},
]

edges = [
    {"from": "frontend", "to": "checkout-service"},
    {"from": "checkout-service", "to": "payments-api"},
    {"from": "payments-api", "to": "payments-db"}
]


@app.get("/")
def root():
    return {"service": "anomiq-topology-engine"}


@app.get("/topology")
def topology():
    return {
        "nodes": nodes,
        "edges": edges
    }