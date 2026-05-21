from collections import namedtuple


Difficulty = namedtuple(
    "Difficulty",
    ["name", "time_limit_ms", "arrow_count", "enemy_speed"],
)


DIFFICULTIES = {
    "easy": Difficulty("Easy", 120000, 125, 5),
    "medium": Difficulty("Medium", 90000, 100, 7),
    "hard": Difficulty("Hard", 60000, 75, 9),
}


def get_difficulty(name):
    return DIFFICULTIES.get(name, DIFFICULTIES["medium"])
