def repair_schema(schema, validation):

    if validation["valid"]:
        return schema

    if "ui_schema" not in schema:
        schema["ui_schema"] = {}

    if "api_schema" not in schema:
        schema["api_schema"] = {}

    if "db_schema" not in schema:
        schema["db_schema"] = {}

    return schema