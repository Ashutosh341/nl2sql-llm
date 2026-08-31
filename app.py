import json

from modules.schema_loader import load_schema
from modules.knowledge_manager import KnowledgeManager
from modules.sql_generator import SQLGenerator
from modules.sql_validator import SQLValidator




with open("config/config.json", "r", encoding="utf-8") as file:
    config = json.load(file)



##loading schema

schema = load_schema(
    config["schema_file"]
)



with open(
    config["analysis_prompt"],
    "r",
    encoding="utf-8"
) as file:

    analysis_prompt = file.read()


with open(
    config["sql_prompt"],
    "r",
    encoding="utf-8"
) as file:

    sql_prompt = file.read()


with open(
    config["correction_prompt"],
    "r",
    encoding="utf-8"
) as file:

    correction_prompt = file.read()


##knowledge

knowledge_manager = KnowledgeManager(
    config["rules_file"],
    config["mistakes_file"]
)

generator = SQLGenerator(
    config["model"]
)

validator = SQLValidator()



##code main

while True:

    print("\n" + "=" * 70)

    question = input(
        "Enter your question (type 'exit' to quit): "
    )

    if question.strip().lower() == "exit":

        print("Exiting...")
        break


    
    rules, mistakes = knowledge_manager.get_knowledge()


    

    schema_text = json.dumps(
        schema,
        indent=2
    )

    rules_text = json.dumps(
        rules,
        indent=2
    )

    mistakes_text = json.dumps(
        mistakes,
        indent=2
    )


    # ------------------------------------------------
    # STEP 1
    # ANALYZE USER QUESTION
    # ------------------------------------------------

    print("\nAnalyzing requirement...")

    plan = generator.analyze(
        analysis_prompt,
        schema_text,
        rules_text,
        mistakes_text,
        question
    )

    print("\nSQL PLAN:")
    print(plan)


    # ------------------------------------------------
    # STEP 2
    # GENERATE SQL
    # ------------------------------------------------

    print("\nGenerating SQL...")

    sql = generator.generate_sql(
        sql_prompt,
        schema_text,
        rules_text,
        mistakes_text,
        question,
        plan
    )

    sql = sql.strip()

    print("\nGENERATED SQL:")
    print(sql)


    # ------------------------------------------------
    # STEP 3
    # VALIDATE
    # ------------------------------------------------

    errors = validator.validate(
        sql,
        question
    )


    # ------------------------------------------------
    # STEP 4
    # CORRECTION LOOP
    # ------------------------------------------------

    attempt = 0

    while errors and attempt < config["max_correction_attempts"]:

        attempt += 1

        print(
            f"\nValidation failed. "
            f"Correction attempt {attempt}..."
        )

        print("\nProblems:")

        for error in errors:

            print(
                "-",
                error
            )


        sql = generator.correct_sql(
            correction_prompt,
            schema_text,
            rules_text,
            question,
            sql,
            "\n".join(errors)
        )

        sql = sql.strip()

        print("\nCORRECTED SQL:")
        print(sql)


        errors = validator.validate(
            sql,
            question
        )


    #result

    if not errors:

        print("\nSQL VALIDATION: PASSED")

        print("\nFINAL SQL:")
        print(sql)

    else:

        print("\nSQL VALIDATION: FAILED")

        print(
            "\nThe model could not produce a query "
            "that passed validation."
        )

        print("\nRemaining problems:")

        for error in errors:

            print(
                "-",
                error
            )