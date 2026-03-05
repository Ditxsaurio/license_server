from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import init_db
from license_service import validate_license, consume_license

app = FastAPI()

init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/api/validate")
def check_license(data: dict):

    license_key = data["license"]
    device_id = data["device"]

    valid = validate_license(license_key, device_id)

    return {
        "valid": valid
    }


@app.post("/api/consume")
def use_license(data: dict):

    license_key = data["license"]

    consume_license(license_key)

    return {
        "status": "consumed"
    }