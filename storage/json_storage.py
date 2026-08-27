import json
import os

class JsonStorage():
    
    def __init__(self, path: str) -> None:
        self.path = path
        
    def load(self) -> list:
        if not os.path.exists(self.path):
            return []

        with open(self.path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data

    def save(self, data: list) -> None:
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent = 4)