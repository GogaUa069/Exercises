import yaml

colors = ["red", "orange", "yellow", "green", "blue", "pink", "black", "silver", "golden", "rainbow"]


class DataManager:
    PATH = "data.yaml"
    ENCODING = "utf-8"

    def __init__(self):
        self.data = self.get_data()

    def get_data(self):
        with open(self.PATH, "r", encoding=self.ENCODING) as file:
            data = yaml.safe_load(file)
        return data

    def set_data(self, data):
        with open(self.PATH, "w", encoding=self.ENCODING) as file:
            yaml.safe_dump(data, file, sort_keys=False)

    def add_data(self):
        self.data["counter"] += 1

        number = self.data["counter"]
        marbles = sorted(input("colors: ").split(", "), key=lambda x: colors.index(x))
        bet = input("bet: ")
        winner = input("winner: ")
        data = {number: {"marbles": marbles, "bet": bet, "winner": winner}}
        self.data.update(data)
        self.set_data(self.data)


data_manager = DataManager()
data_manager.add_data()
