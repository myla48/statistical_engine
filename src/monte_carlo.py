import random

def simulate_crashes(days):
    crashes = 0

    for i in range(days):
        chance = random.random()

        if chance < 0.045:
            crashes += 1

    print("Total crashes:", crashes)
    print("Probability:", crashes / days)