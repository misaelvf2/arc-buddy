import csv
from dataclasses import dataclass
from enum import StrEnum


class Rarity(StrEnum):
    COMMON = "Common"
    UNCOMMON = "Uncommon"
    RARE = "Rare"
    EPIC = "Epic"
    LEGENDARY = "Legendary"


class Category(StrEnum):
    BASIC_MATERIAL = "Basic Material"
    QUICK_USE = "Quick Use"
    TOPSIDE_MATERIAL = "Topside Material"
    REFINED_MATERIAL = "Refined Material"
    NATURE = "Nature"
    TRINKET = "Trinket"
    RECYCLABLE = "Recyclable"
    ADVANCED_MATERIAL = "Advanced Material"
    KEY = "Key"
    MODIFICATION = "Modification"
    AUGMENT = "Augment"
    AMMUNITION = "Ammunition"
    SHIELD = "Shield"
    MISC = "Misc"


@dataclass
class Item:
    name: str
    rarity: str
    recycles_to: list[str]
    # weight: float
    category: str
    required_for: list[str]
    sell_price: float | None = None
    stack_size: int | None = None


def _empty_to_none(value: str) -> str | None:
    """Convert empty strings to None."""
    return None if value == "" else value


if __name__ == "__main__":
    items = []

    with open("arcraiders_loot.csv", "r") as f:
        reader = csv.DictReader(f, restval=None)
        for row in reader:
            sell_price = _empty_to_none(row["Sell Price"])
            stack_size = _empty_to_none(row["Stack Size"])
            required_for = _empty_to_none(row["Required for"])

            items.append(
                Item(
                    name=row["Item"],
                    rarity=row["Rarity"],
                    recycles_to=row["Recycles To"].split(";"),
                    sell_price=float(sell_price) if sell_price else None,
                    stack_size=int(stack_size) if stack_size else None,
                    category=Category(row["Category"]),
                    required_for=required_for.split(";") if required_for else [],
                )
            )
