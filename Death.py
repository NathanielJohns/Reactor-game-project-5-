import random


def is_player_dead(death_chance=0.5):
    """Return True when a random roll results in death."""
    return random.random() < death_chance

