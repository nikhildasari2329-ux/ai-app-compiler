def simulate_runtime(schema):

    executable = True

    if not schema["db_schema"]:
        executable = False

    return {
        "execution_ready": executable
    }