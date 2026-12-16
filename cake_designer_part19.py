# === Stage 19: Аномальные значения ===
# Project: CakeDesigner
import statistics


def detect_anomalies(cake_data, field="торт", k=3.0):
    values = [row[field] for row in cake_data if isinstance(row.get(field), (int, float))]
    if not values:
        return []
    median = statistics.median(values)
    mad = statistics.median([abs(v - median) for v in values])
    if mad == 0:
        std = statistics.pstdev(values)
        threshold = k * std if std > 0 else None
        if threshold is None:
            return []
        return [v for v in values if abs(v - median) > threshold]
    scaled = [abs(v - median) / mad for v in values]
    return [v for v, s in zip(values, scaled) if s > k]


if __name__ == "__main__":
    sample = [
        {"название": "Клубничный", "диаметр": 20, "начинка": "сливки", "торт": 1200},
        {"название": "Шоколадный", "диаметр": 22, "начинка": "шоколад", "торт": 1350},
        {"название": "Ванильный", "диаметр": 18, "начинка": "ваниль", "торт": 1100},
        {"название": "Яблочный", "диаметр": 20, "начинка": "яблоко", "торт": 1250},
        {"название": "Ошибочный", "диаметр": 21, "начинка": "сливки", "торт": 99999},
    ]
    anomalies = detect_anomalies(sample, field="торт")
    print("Аномальные значения:", anomalies)
