# === Stage 15: История изменений ===
# Project: CakeDesigner
from datetime import datetime


class CakeHistoryEntry:
    def __init__(self, field_name, old_value, new_value, changed_at):
        self.field_name = field_name
        self.old_value = old_value
        self.new_value = new_value
        self.changed_at = changed_at

    def describe(self):
        return (
            f"{self.changed_at}: поле '{self.field_name}' изменено "
            f"с {self.old_value!r} на {self.new_value!r}"
        )


class CakeHistory:
    def __init__(self):
        self.entries = []

    def record_change(self, field_name, old_value, new_value):
        entry = CakeHistoryEntry(
            field_name=field_name,
            old_value=old_value,
            new_value=new_value,
            changed_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        )
        self.entries.append(entry)
        return entry

    def get_changes(self, field_name=None):
        if field_name is None:
            return self.entries
        return [entry for entry in self.entries if entry.field_name == field_name]

    def is_empty(self):
        return len(self.entries) == 0

    def latest_change(self):
        if not self.entries:
            return None
        return self.entries[-1]

    def format_report(self):
        if self.is_empty():
            return "История изменений пуста."
        lines = []
        for entry in reversed(self.entries):
            lines.append("  " + entry.describe())
        return "\n".join(lines)


class Cake:
    def __init__(self, name, diameter, filling, price):
        self.name = name
        self.diameter = diameter
        self.filling = filling
        self.price = price
        self.history = CakeHistory()

    def set_name(self, name):
        if self.name != name:
            self.history.record_change("name", self.name, name)
        self.name = name

    def set_diameter(self, diameter):
        if self.diameter != diameter:
            self.history.record_change("diameter", self.diameter, diameter)
        self.diameter = diameter

    def set_filling(self, filling):
        if self.filling != filling:
            self.history.record_change("filling", self.filling, filling)
        self.filling = filling

    def set_price(self, price):
        if self.price != price:
            self.history.record_change("price", self.price, price)
        self.price = price

    def get_history_report(self):
        return self.history.format_report()
