import json
import os


class KnowledgeManager:

    def __init__(self, rules_file, mistakes_file):
        self.rules_file = rules_file
        self.mistakes_file = mistakes_file

    def load_rules(self):
        with open(self.rules_file, "r", encoding="utf-8") as file:
            return json.load(file)

    def load_mistakes(self):
        with open(self.mistakes_file, "r", encoding="utf-8") as file:
            return json.load(file)

    def add_mistake(self, mistake):

        data = self.load_mistakes()

        data["mistakes"].append(mistake)

        with open(self.mistakes_file, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def get_knowledge(self):

        rules = self.load_rules()
        mistakes = self.load_mistakes()

        return rules, mistakes