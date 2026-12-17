import os

ENTRY = """Brown-Butter Vanilla-Coffee Room Scent
Needs: 750 ml water; 2 tbsp coffee beans, cracked with a rolling pin; 1 tsp butter; 2 tsp brown sugar; 5 cm orange peel, pith trimmed; 1 crushed cardamom pod; pinch of salt; 1.5 tsp vanilla extract.
1. Melt butter on low heat 2 minutes, till nutty-gold.
2. Stir in sugar 30 seconds to thin caramel; add the water.
3. Add beans, peel, cardamom, salt. Simmer barely 25 minutes, never boil; top up 100 ml water if needed.
4. Off heat stir in vanilla, rest 5 minutes, leave uncovered in the room. Re-warm 5 minutes hourly. Room only: never on skin or to drink.
Cracked beans release coffee slowly, keeping it round; vanilla added last stays bright. Brown butter, caramel and orange make it plush, like a patisserie beside a quiet cafe: warm, balanced, luxurious.
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
