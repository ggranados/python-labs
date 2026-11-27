from collections import defaultdict
from dataclasses import dataclass, replace


@dataclass
class Product:
    name: str
    price: float
    quantity: int
    category: str


# ── total_value ────────────────────────────────────────────────────────────────
# Java: for loop acumulando en variable
def total_value_loop(products: list[Product]) -> float:
    result = 0
    for p in products:
        result += p.price * p.quantity
    return result


# Python: sum() con generator expression — no crea lista intermedia (más eficiente)
def total_value(products: list[Product]) -> float:
    return sum(p.price * p.quantity for p in products)


# ── by_category ────────────────────────────────────────────────────────────────
# Java: HashMap con getOrDefault / computeIfAbsent
def by_category_loop(products: list[Product]) -> dict[str, list[Product]]:
    result: dict[str, list[Product]] = {}
    for p in products:
        if p.category not in result:
            result[p.category] = []
        result[p.category].append(p)
    return result

# Dict comprehension + set comprehension: más declarativo, pero itera products N+1 veces
# Preferir defaultdict para listas grandes
def by_category_dict_comprehension(products: list[Product]) -> dict[str, list[Product]]:
    return {
        category: [p for p in products if p.category == category]
        for category in {p.category for p in products}
    }

# defaultdict(list) elimina el if-not-in: append directo aunque la clave no exista
def by_category(products: list[Product]) -> dict[str, list[Product]]:
    result: defaultdict[str, list[Product]] = defaultdict(list)
    for p in products:
        result[p.category].append(p)
    return dict(result)




# ── top_expensive ──────────────────────────────────────────────────────────────
# sorted() acepta key= (función aplicada a cada elemento para comparar)
# reverse=True + slice [:n] evita ordenar DESC y luego invertir
def top_expensive(products: list[Product], n: int = 3) -> list[Product]:
    return sorted(products, key=lambda p: p.price, reverse=True)[:n]


# ── apply_discount ─────────────────────────────────────────────────────────────
# dataclasses.replace() copia el objeto sobreescribiendo solo los campos indicados
# Equivalente a Java 16+ record.with(field=value) — robusto si se añaden campos al dataclass
def apply_discount(products: list[Product], pct: float) -> list[Product]:
    return [replace(p, price=p.price * (1 - pct / 100)) for p in products]


# ── summary_report ─────────────────────────────────────────────────────────────
def summary_report(products: list[Product]) -> None:
    print(f"- Valor total del inventario: {total_value(products):.2f}")

    print("- Productos por categoría:")
    for cat, prods in by_category(products).items():
        print(f"  [{cat}]")
        for p in prods:
            print(f"    * {p.name}")

    n = 3
    print(f"- Los {n} productos más caros:")
    for p in top_expensive(products, n):
        print(f"  * {p.name} ${p.price:.2f}")

    print("- Productos con 20% de descuento:")
    for p in apply_discount(products, 20):
        print(f"  * {p.name} ${p.price:.2f}")


if __name__ == "__main__":
    products = [
        Product("Apple", 0.5, 10, "Fruit"),
        Product("Banana", 0.3, 20, "Fruit"),
        Product("Orange", 0.7, 15, "Fruit"),
        Product("Carrot", 0.3, 21, "Veggie"),
    ]

    summary_report(products)
