def validate_schema(schema):

    errors = []

    if "ui_schema" not in schema:
        errors.append("UI schema missing")

    if "api_schema" not in schema:
        errors.append("API schema missing")

    if "db_schema" not in schema:
        errors.append("DB schema missing")

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }