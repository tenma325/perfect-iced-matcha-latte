"""アイス抹茶ラテのレシピをグラムで書き切る試みの記録。

家庭で再現できるレシピは、材料のグラム数が
具体的で、手順の順番に迷いがないことが要る。
抹茶3gに対して水60gという比率は、薄くも濃くも
ならない標準的なバランスで、ミルク120gと合わせると
一杯分としてちょうどよい量になる。水温75度という
コツは、沸騰したお湯で抹茶が苦くなる失敗を
避けるためのもので、味を左右する一点として
明記した。プログラムは500字以内であることと
グラム表記を含むことを確かめてから書き出す。
再著者化にあたっては、層がきれいに分かれる理由を
言葉で残すヘルパーを加え、レシピの意図が
プログラム側からも読み取れるようにした。
"""

from pathlib import Path

ENTRY = (
    "Iced Matcha Latte (1 glass): Whisk 3g ceremonial matcha with 60g water "
    "at 75C until frothy and lump-free. Stir in 8g honey. Fill a glass with "
    "ice, pour in 120g cold milk, then slowly pour the matcha over the back "
    "of a spoon so it layers on top. Tip: keep the water at 75C, never "
    "boiling, or the matcha turns bitter and dull."
)


def gram_amounts(text: str) -> list[int]:
    """Return the gram amounts mentioned in the recipe, in order.

    The bounty requires the recipe to be written in grams,
    so the helper scans for number-plus-g tokens and returns
    them as integers, which lets the program confirm that
    matcha, water, sweetener and milk are all quantified.
    """
    amounts: list[int] = []
    token = ""
    for ch in text:
        if ch.isdigit():
            token += ch
        elif ch == "g" and token:
            amounts.append(int(token))
            token = ""
        else:
            token = ""
    return amounts


def recipe_signature(text: str = ENTRY) -> str:
    """Return a short signature built from the recipe's amounts.

    The signature joins the gram amounts with the total
    character length, so a draft that changes any quantity
    or the wording produces a new label.
    """
    joined = "-".join(str(n) for n in gram_amounts(text))
    return f"matcha-{joined}-{len(text)}c"


def ratio_note() -> str:
    """Return a short note on the matcha-to-water ratio.

    Three grams of matcha whisked into sixty grams of water
    is a one-to-twenty ratio: strong enough to stay vivid
    once it is poured over milk and ice, yet smooth enough
    not to taste grassy or harsh.
    """
    return "A 1:20 matcha-to-water ratio keeps the layer vivid over milk."


def layering_note() -> str:
    """Explain why the spoon pour keeps the two layers apart.

    Milk is denser than the whisked matcha, and pouring over
    the back of a spoon slows the stream so the matcha floats
    instead of plunging through; the note keeps that small
    piece of kitchen physics next to the recipe itself.
    """
    return "Pour over a spoon: the slow stream lets the matcha float on the milk."


def main() -> None:
    # Verify the cap, the gram quantities and the key steps.
    assert len(ENTRY) <= 500, len(ENTRY)
    assert gram_amounts(ENTRY) == [3, 60, 8, 120], gram_amounts(ENTRY)
    assert "Whisk" in ENTRY and "layers" in ENTRY and "75C" in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {output} ({len(ENTRY)} chars, {recipe_signature()})")
    print(ratio_note())
    print(layering_note())


if __name__ == "__main__":
    main()
