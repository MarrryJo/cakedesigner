# === Stage 17: Недельный отчёт ===
# Project: CakeDesigner
def build_weekly_report(cakes):
    lines = []
    lines.append("=" * 78)
    lines.append("НЕДЕЛЬНЫЙ ОТЧЕТ КОНСТРУКТОРА ТОРТОВ")
    lines.append("=" * 78)
    lines.append("")

    if not cakes:
        lines.append("За отчётный период торты не конструировались.")
        lines.append("=" * 78)
        return "\n".join(lines)

    lines.append("СВОДКА ПО ЯРУСАМ:")
    lines.append("-" * 78)
    lines.append(f"{'Название торта':<24} {'Ярусов':>8} {'Средний диаметр':>16}")
    lines.append("-" * 78)

    total_layers = 0
    diameter_sum = 0.0
    layers_per_cake = {cake["название"]: 0 for cake in cakes}
    diameter_by_cake = {cake["название"]: [] for cake in cakes}

    for cake in cakes:
        layers = cake.get("ярусы", [])
        layers_per_cake[cake["название"]] = len(layers)
        total_layers += len(layers)
        for layer in layers:
            diameter_sum += layer.get("диаметр", 0)
            diameter_by_cake[cake["название"]].append(layer.get("диаметр", 0))

    for cake in cakes:
        name = cake["название"]
        count = layers_per_cake[name]
        avg_d = (sum(diameter_by_cake[name]) / count) if count else 0.0
        lines.append(f"{name:<24} {count:>8} {avg_d:>16.1f}")

    lines.append("-" * 78)
    lines.append(f"{'ИТОГО':<24} {total_layers:>8} {'':>16}")
    lines.append("")

    lines.append("СРЕДНИЕ НАЧИНКИ ПО ТОРТАМ:")
    lines.append("-" * 78)
    filling_sum = {name: 0.0 for name in layers_per_cake}
    filling_count = {name: 0 for name in layers_per_cake}
    for cake in cakes:
        name = cake["название"]
        for layer in cake.get("ярусы", []):
            filling = layer.get("начинка", "без начинки")
            filling_sum[name] += len(str(filling))
            filling_count[name] += 1
    lines.append(f"{'Название торта':<24} {'Средняя начинка':>16}")
    lines.append("-" * 78)
    for cake in cakes:
        name = cake["название"]
        avg_len = (filling_sum[name] / filling_count[name]) if filling_count[name] else 0.0
        lines.append(f"{name:<24} {avg_len:>16.1f}")
    lines.append("-" * 78)

    lines.append("")
    lines.append("СМЕТА:")
    lines.append("-" * 78)
    total_price = 0.0
    for cake in cakes:
        price = cake.get("цена", 0)
        total_price += price
        lines.append(f"{cake['название']:<24} {price:>10.2f} руб.")
    lines.append("-" * 78)
    lines.append(f"{'ВСЕГО':<24} {total_price:>10.2f} руб.")
    lines.append("=" * 78)

    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {
            "название": "Ванильный",
            "диаметр": 22,
            "начинка": "Сливочный крем",
            "цена": 3500.0,
            "ярусы": [
                {"диаметр": 22, "начинка": "Сливочный крем"},
                {"диаметр": 22, "начинка": "Ванильный мусс"},
            ],
        },
        {
            "название": "Шоколадный",
            "диаметр": 28,
            "начинка": "Тёмный шоколад",
            "цена": 5200.0,
            "ярусы": [
                {"диаметр": 28, "начинка": "Тёмный шоколад"},
                {"диаметр": 24, "начинка": "Карамель"},
                {"диаметр": 20, "начинка": "Шоколадный ганаш"},
            ],
        },
    ]

    print(build_weekly_report(sample))
