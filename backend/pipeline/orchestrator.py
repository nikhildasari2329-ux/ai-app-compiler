from pipeline.intent_extractor import extract_intent
from pipeline.system_designer import design_system
from pipeline.schema_generator import generate_schema
from pipeline.validator import validate_schema
from pipeline.repair_engine import repair_schema
from runtime.runtime_simulator import simulate_runtime


def run_pipeline(user_prompt):

    # Stage 1
    intent = extract_intent(user_prompt)

    # Stage 2
    architecture = design_system(intent)

    # Stage 3
    schema = generate_schema(intent, architecture)

    # Stage 4
    validation = validate_schema(schema)

    # Stage 5
    repaired_schema = repair_schema(schema, validation)

    # Stage 6
    runtime = simulate_runtime(repaired_schema)

    return {
        "intent": intent,
        "architecture": architecture,
        "schema": repaired_schema,
        "validation": validation,
        "runtime": runtime
    }