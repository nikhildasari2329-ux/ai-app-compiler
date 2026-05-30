def design_system(intent):

    architecture = {
        "database_entities": [],
        "api_modules": [],
        "ui_modules": [],
        "auth_required": False
    }

    features = str(intent.get("features", [])).lower()

    if "login" in features:
        architecture["auth_required"] = True

    if "contacts" in features:
        architecture["database_entities"].append("contacts")

    if "dashboard" in features:
        architecture["ui_modules"].append("dashboard")

    return architecture