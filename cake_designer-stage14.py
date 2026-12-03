# === Stage 14: Смена статуса ===
# Project: CakeDesigner
ALLOWED_TRANSITIONS = {
    "заказан": {"в работе", "готов", "отменен"},
    "в работе": {"готов", "отменен"},
    "готов": {"отменен"},
    "отменен": set(),
}

DEFAULT_CAUSES = {
    ("заказан", "готов"): "выпечен и оформлен",
    ("заказан", "в работе"): "начата подготовка",
    ("заказан", "отменен"): "заказ отменен клиентом",
    ("в работе", "готов"): "ярусы готовы к сборке",
    ("в работе", "отменен"): "заказ отменен",
    ("готов", "отменен"): "отменен после готовности",
}


class InvalidTransitionError(Exception):
    pass


class Cake:
    def __init__(self, name, diameter, filling, price):
        self.name = name
        self.diameter = diameter
        self.filling = filling
        self.price = price
        self.status = "заказан"
        self.history = []

    def change_status(self, new_status, reason):
        old_status = self.status
        if new_status not in ALLOWED_TRANSITIONS.get(old_status, set()):
            raise InvalidTransitionError(
                f"Переход из '{old_status}' в '{new_status}' невозможен"
            )
        self.status = new_status
        self.history.append((old_status, new_status, reason))
        return new_status


def make_cake(name, diameter, filling, price):
    return Cake(name, diameter, filling, price)


def build_status_history(cake):
    for old_status, new_status, reason in cake.history:
        print(f"{cake.name}: {old_status} -> {new_status} ({reason})")
    return cake.history


if __name__ == "__main__":
    tier = make_cake("Свадебный", 30, "крем", 15000)
    print("Статус:", tier.status)

    tier.change_status("в работе", "начата сборка ярусов")
    tier.change_status("готов", "оформление завершено")
    build_status_history(tier)

    try:
        tier.change_status("заказан", "недопустимый переход")
    except InvalidTransitionError as exc:
        print("Ошибка:", exc)
