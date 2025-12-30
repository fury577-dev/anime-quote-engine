import random

def load_quotes(filename="quotes.txt"):
    quotes = []

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 3:
                continue

            character, anime, quote = parts
            quotes.append({
                "character": character,
                "anime": anime,
                "quote": quote
            })

    return quotes


def main():
    quotes = load_quotes()

    if not quotes:
        print("❌ No quotes found.")
        return

    q = random.choice(quotes)

    print()
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f"  {q['character']}  ({q['anime']})")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print(f'  "{q["quote"]}"')
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print()


if __name__ == "__main__":
    main()
