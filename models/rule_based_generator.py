import json
import os

class RuleBasedGenerator:
    def __init__(self):
        data_path = os.path.join("data", "snippets.json")
        with open(data_path, "r") as f:
            self.snippets = json.load(f)

    def generate(self, user_input):
        user_input = user_input.lower()
        for key in self.snippets:
            if key in user_input:
                return self.snippets[key]
        return "❌ No matching snippet found. Try another description!"
