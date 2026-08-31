from langchain_ollama import OllamaLLM


class SQLGenerator:

    def __init__(self, model_name):

        self.llm = OllamaLLM(
            model=model_name
        )

    def generate(self, prompt):

        return self.llm.invoke(prompt)

    def analyze(
        self,
        prompt_template,
        schema,
        rules,
        mistakes,
        question
    ):

        prompt = prompt_template.format(
            schema=schema,
            rules=rules,
            mistakes=mistakes,
            question=question
        )

        return self.llm.invoke(prompt)

    def generate_sql(
        self,
        prompt_template,
        schema,
        rules,
        mistakes,
        question,
        plan
    ):

        prompt = prompt_template.format(
            schema=schema,
            rules=rules,
            mistakes=mistakes,
            question=question,
            plan=plan
        )

        return self.llm.invoke(prompt)

    def correct_sql(
        self,
        prompt_template,
        schema,
        rules,
        question,
        sql,
        errors
    ):

        prompt = prompt_template.format(
            schema=schema,
            rules=rules,
            question=question,
            sql=sql,
            errors=errors
        )

        return self.llm.invoke(prompt)