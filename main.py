"""Midnight Wok — Seriously Upgraded Fried Rice entry for make.fun.

Prints the complete recipe. Run: python3 main.py
"""
import pathlib

RECIPE = (pathlib.Path(__file__).parent / "RECIPE.md").read_text(encoding="utf-8")

if __name__ == "__main__":
    print(RECIPE)
