import os

ENTRY = """Brown-Butter Vanilla-Coffee Room Scent
Needs: 750 ml water; 2 tbsp coffee beans, lightly cracked; 1/2 tsp butter; 2 tsp brown sugar; 5 cm orange peel, no pith; 1/2 crushed cardamom pod; 1/16 tsp salt; 1 vanilla pod, split.
1. Melt butter on lowest heat 2 minutes, till nutty-gold. Stir in sugar 30 seconds; add water carefully.
2. Scrape vanilla seeds into a cup; add pod, beans, peel, cardamom, salt. Bare simmer 25 minutes, never boil.
3. Off heat, stir in seeds; steep 5 minutes. Set pan on a heatproof mat in the room; re-warm 5 minutes hourly, attended. Room only: never on skin or to drink.
Cracked beans release coffee slowly, keeping it round; late vanilla seeds stay bright. Brown butter, caramel and orange make it plush, like a patisserie beside a quiet cafe: warm, balanced, luxurious.
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
