# AI App Compiler

## Overview

AI App Compiler is a FastAPI-based backend application that converts a user prompt into a basic application architecture and automatically generates project artifacts such as UI schema, API schema, and database schema.

The project demonstrates automated application planning and code-generation concepts using Python and FastAPI.

---

## Features

- Generate application architecture from a prompt
- Generate UI schema
- Generate API schema
- Generate database schema
- Save generated files automatically
- REST API built with FastAPI
- Interactive Swagger documentation

---

## Tech Stack

- Python 3.x
- FastAPI
- Pydantic
- Uvicorn
- JSON

---

## Project Structure

```text
AI_APP_COMPILER/
│
├── backend/
│   ├── main.py
│   ├── outputs/
│   │   ├── architecture.json
│   │   ├── ui_schema.json
│   │   ├── api_schema.json
│   │   └── database_schema.sql
│   │
│   ├── pipeline/
│   ├── runtime/
│   ├── schemas/
│   └── utils/
│
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the project

```bash
git clone <repository-url>
cd AI_APP_COMPILER
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/Mac:

```bash
source venv/bin/activate
```

### 4. Install Dependencies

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

Server will start at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### Generate Application Architecture

**POST**

```text
/generate
```

### Request Body

```json
{
  "prompt": "Build a CRM application"
}
```

### Sample Response

```json
{
  "success": true,
  "message": "App generated successfully",
  "architecture": {
    "app_name": "Build a CRM application",
    "frontend": "React",
    "backend": "FastAPI",
    "database": "SQLite",
    "features": [
      "Authentication",
      "Dashboard",
      "CRUD Operations",
      "Analytics"
    ]
  },
  "generated_files": [
    "outputs/architecture.json",
    "outputs/ui_schema.json",
    "outputs/api_schema.json",
    "outputs/database_schema.sql"
  ]
}
```

---

## Generated Files

### architecture.json

Contains application architecture details.

### ui_schema.json

Contains UI screen definitions and components.

### api_schema.json

Contains API endpoint definitions.

### database_schema.sql

Contains database schema and table definitions.

---

## Example Use Case

Input:

```json
{
  "prompt": "Build an E-Commerce Platform"
}
```

Output:

- Application Architecture
- UI Schema
- API Schema
- Database Schema

All files are automatically generated and stored inside the outputs folder.

---

## Future Enhancements

- AI-powered architecture generation
- React code generation
- FastAPI code generation
- Database migration generation
- Docker deployment support
- Cloud deployment support

---

## Author

Nikhil

AI App Compiler Project – 2026