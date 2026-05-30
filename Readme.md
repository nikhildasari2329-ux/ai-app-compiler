# AI App Compiler

## Project Overview

AI App Compiler is a FastAPI-based application that generates a basic application architecture from a user prompt and automatically creates project artifacts such as architecture definitions, UI schema, API schema, and database schema.

The project demonstrates backend API development, JSON processing, file generation, and project automation using Python and FastAPI.

---

## Features

* Generate application architecture from user prompts
* Generate UI schema
* Generate API schema
* Generate database schema
* Save generated files automatically
* REST API implementation using FastAPI
* Interactive API documentation using Swagger UI

---

## Technology Stack

* Python
* FastAPI
* Pydantic
* Uvicorn
* JSON

---

## Project Structure

AI APP COMPILER

├── README.md

├── requirements.txt

└── backend

    ├── main.py

    ├── outputs

    │   ├── architecture.json

    │   ├── ui_schema.json

    │   ├── api_schema.json

    │   └── database_schema.sql

---

## Installation

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Navigate to the backend folder:

```bash
cd backend
```

Run the FastAPI server:

```bash
uvicorn main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### POST /generate

Request:

```json
{
  "prompt": "Build a CRM Application"
}
```

Response:

```json
{
  "success": true,
  "message": "App generated successfully"
}
```

---

## Generated Files

### architecture.json

Stores generated application architecture information.

### ui_schema.json

Stores generated UI definitions.

### api_schema.json

Stores generated API endpoint definitions.

### database_schema.sql

Stores generated database schema information.

---

## Future Improvements

* AI-powered architecture generation
* Frontend code generation
* Backend code generation
* Multi-database support
* Cloud deployment integration
* Docker support

---

## Author

Nikhil

AI App Compiler Project
