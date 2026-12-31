import json
import os

class GameStorage:
    path = "save.json"

    def save(self, data):
        with open(self.path, "w") as file:
            json.dump(data, file, indent = 4)

    def load(self):
        if not os.path.exists(self.path):
            return None
        with open(self.path) as file:
            return json.load(file)