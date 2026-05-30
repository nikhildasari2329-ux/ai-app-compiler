from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os
import re

app = FastAPI()


# ==============================
# REQUEST MODEL
# ==============================

class PromptRequest(BaseModel):
    prompt: str


# ==============================
# HOME ROUTE
# ==============================

@app.get("/")
def home():
    return {
        "message": "AI App Compiler Backend Running"
    }


# ==============================
# JSON CLEANER
# ==============================

def clean_json_response(text: str):
    try:
        text = re.sub(r"```json", "", text)
        text = re.sub(r"```", "", text)

        start = text.find("{")
        end = text.rfind("}") + 1

        if start == -1 or end == 0:
            raise ValueError("No valid JSON found")

        json_text = text[start:end]

        json_text = re.sub(r"[\x00-\x1F\x7F]", "", json_text)

        return json.loads(json_text)

    except Exception as e:
        print("\n========= JSON PARSE ERROR =========")
        print(str(e))
        print("\n========= RAW RESPONSE =========")
        print(text)
        raise e


# ==============================
# GENERATE ROUTE
# ==============================

@app.post("/generate")
def generate(data: PromptRequest):
    try:

        # Architecture
        architecture = {
            "app_name": data.prompt,
            "frontend": "React",
            "backend": "FastAPI",
            "database": "SQLite",
            "features": [
                "Authentication",
                "Dashboard",
                "CRUD Operations",
                "Analytics"
            ]
        }

        # Create outputs folder
        os.makedirs("outputs", exist_ok=True)

        # ----------------------------------
        # architecture.json
        # ----------------------------------
        with open("outputs/architecture.json", "w") as f:
            json.dump(architecture, f, indent=4)

        # ----------------------------------
        # ui_schema.json
        # ----------------------------------
        ui_schema = {
            "pages": [
                {
                    "name": "Login",
                    "path": "/login"
                },
                {
                    "name": "Dashboard",
                    "path": "/dashboard"
                },
                {
                    "name": "Customers",
                    "path": "/customers"
                },
                {
                    "name": "Reports",
                    "path": "/reports"
                }
            ]
        }

        with open("outputs/ui_schema.json", "w") as f:
            json.dump(ui_schema, f, indent=4)

        # ----------------------------------
        # api_schema.json
        # ----------------------------------
        api_schema = {
            "endpoints": [
                {
                    "method": "POST",
                    "path": "/login"
                },
                {
                    "method": "GET",
                    "path": "/customers"
                },
                {
                    "method": "POST",
                    "path": "/customers"
                },
                {
                    "method": "GET",
                    "path": "/reports"
                }
            ]
        }

        with open("outputs/api_schema.json", "w") as f:
            json.dump(api_schema, f, indent=4)

        # ----------------------------------
        # database_schema.sql
        # ----------------------------------
        sql_schema = """
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    username TEXT NOT NULL,
    password TEXT NOT NULL
);

CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL
);

CREATE TABLE reports (
    id INTEGER PRIMARY KEY,
    report_name TEXT NOT NULL
);
"""

        with open("outputs/database_schema.sql", "w") as f:
            f.write(sql_schema)

        return {
            "success": True,
            "message": "App generated successfully",
            "architecture": architecture,
            "generated_files": [
                "outputs/architecture.json",
                "outputs/ui_schema.json",
                "outputs/api_schema.json",
                "outputs/database_schema.sql"
            ]
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )