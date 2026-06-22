import random


ACHIEVEMENTS = [
    "First Steps", "Boss Slayer", "Master Explorer", "Speed Runner",
    "Untouchable", "Collector Supreme", "World Savior", "Crafting Genius",
    "Survivor", "Strategist", "Treasure Hunter", "Sharp Mind",
    "Unstoppable", "Hidden Path Finder"
]


def gen_player_achievements() -> set[str]:
    count = random.randint(4, 10)
    return set(random.sample(ACHIEVEMENTS, count))


def main() -> None:
    print("=== Achievement Tracker System ===\n")

    players = {
        "Alice": gen_player_achievements(),
        "Bob": gen_player_achievements(),
        "Charlie": gen_player_achievements(),
        "Dylan": gen_player_achievements(),
    }

    for name, achievements in players.items():
        print(f"Player {name}: {achievements}")

    all_achievements = set().union(*players.values())
    print(f"\nAll distinct achievements: {all_achievements}")

    common = set(ACHIEVEMENTS).copy()
    for achievements in players.values():
        common = common.intersection(achievements)
    print(f"Common achievements: {common}")

    for name, achievements in players.items():
        others = set().union(*[a for n, a in players.items() if n != name])
        print(f"Only {name} has: {achievements.difference(others)}")

    full_set = set(ACHIEVEMENTS)
    for name, achievements in players.items():
        print(f"{name} is missing: {full_set.difference(achievements)}")


if __name__ == "__main__":
    main()