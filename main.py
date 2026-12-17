import os

TITLE = "Perfect Iced Matcha Latte"
INGREDIENTS = (
    "4g ceremonial matcha, 40g water, 150g cold milk, "
    "10g honey or sugar, 100g ice."
)
STEP_WHISK = (
    "1. Sift matcha into a bowl. Add water at 75°C and whisk fast "
    "in a W motion for 20 seconds, until smooth and lightly frothy."
)
STEP_MILK = (
    "2. Stir sweetener into milk until dissolved. "
    "Fill a glass with ice; pour in the milk."
)
STEP_LAYER = (
    "3. Pour matcha slowly over a spoon's back so it layers on top. "
    "Stir once before drinking."
)
TIP = (
    "Tip: 75°C, not boiling, keeps matcha sweet; "
    "4g per 150g milk tastes vivid, not milky."
)

TEXT = "\n".join(
    [TITLE, INGREDIENTS, STEP_WHISK, STEP_MILK, STEP_LAYER, TIP]
)


def validate(text):
    assert 1 <= len(text) <= 500, "entry must fit the 1-500 character gate"
    for required in ("ceremonial matcha", "water", "milk", "whisk", "layers"):
        assert required in text, f"recipe must mention {required}"
    assert text.strip(), "entry must not be only white space"


def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
