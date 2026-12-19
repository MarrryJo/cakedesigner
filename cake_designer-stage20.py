# === Stage 20: Серии по дням ===
# Project: CakeDesigner
from datetime import date, timedelta


def calculate_consecutive_days(cake, start_date, end_date):
    """Расчёт действий над «торт» для последовательности дней.

    Для каждого дня в диапазоне [start_date, end_date] формируется
    запись о действии с объектом cake. Возвращает список действий.
    """
    actions = []
    current = start_date
    while current <= end_date:
        actions.append(
            {
                "date": current,
                "cake": cake,
                "action": "check",
                "status": "pending",
            }
        )
        current += timedelta(days=1)
    return actions


def find_missing_days(cake, actions, start_date, end_date):
    """Находит дни в диапазоне, для которых у cake нет запланированного действия."""
    covered = {
        action["date"] for action in actions if action["cake"] is cake
    }
    missing = []
    current = start_date
    while current <= end_date:
        if current not in covered:
            missing.append(current)
        current += timedelta(days=1)
    return missing


def mark_days_as_baked(cake, actions, status="baked"):
    """Помечает все действия над cake в списке как выполненные."""
    for action in actions:
        if action["cake"] is cake:
            action["status"] = status
    return actions


def summarize_day_actions(actions, target_date):
    """Возвращает сводку действий по какому-либо дню из списка."""
    return [
        action
        for action in actions
        if action["date"] == target_date
    ]
