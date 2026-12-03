#!/usr/bin/env python3
"""Fridge Raid Breakfast: writes THE FRIDGE-RAID SCRAMBLE to /output/entry.txt."""
import os

ENTRY = """THE FRIDGE-RAID SCRAMBLE
One pan, 10 minutes, $2.35 a plate - about 30 g protein.

YOU NEED
2 eggs ($0.70) - 1 slice bread ($0.25) - 40 g grated cheddar ($0.50) - a handful frozen spinach ($0.30) - 1 tbsp butter ($0.15) - 2 tbsp Greek yogurt ($0.35) - salt, pepper, chilli flakes ($0.10)

METHOD
1. Melt the butter in a pan over medium heat and toast the bread in it until golden, then set the toast aside.
2. Tip in the frozen spinach and cook 2 minutes until wilted and the water has gone.
3. Beat the eggs with a pinch of salt, pour into the pan and stir slowly for 2 minutes until just set and creamy - take it off the heat while it still looks a little wet.
4. Fold in the cheddar and stir until melted and gooey.
5. Pile the scramble onto the toast, dollop with Greek yogurt, and finish with black pepper and chilli flakes.

Creamy eggs, salty melted cheddar, a little heat from the chilli - about 30 g protein per serving. Cheap, fast, filling, and only one pan to wash."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
