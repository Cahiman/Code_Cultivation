class Plant:
    name: str
    height: float
    old: int
    growth: float

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.old} days old")

    def grow(self) -> None:
        self.height = round(self.height + self.growth, 2)

    def age(self) -> None:
        self.old += 1


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.old = 30
    rose.growth = 0.8
    rose.show()
    initial_height = rose.height

    for current_days in range(1, 8):
        print(f"=== Day {current_days} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {round(rose.height - initial_height, 2)}cm")
