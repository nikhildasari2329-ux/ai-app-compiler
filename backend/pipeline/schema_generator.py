def generate_schema(intent, architecture):

    schema = {

        "ui_schema": {
            "pages": intent.get("pages", [])
        },

        "api_schema": {
            "endpoints": [
                {
                    "path": "/login",
                    "method": "POST"
                }
            ]
        },

        "db_schema": {
            "tables": architecture.get("database_entities", [])
        },

        "auth": {
            "enabled": architecture.get("auth_required"),
            "roles": intent.get("roles", [])
        }
    }

    return schema