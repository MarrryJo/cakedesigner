# === Stage 13: Статусы записей ===
# Project: CakeDesigner
from enum import Enum


class CakeStatus(Enum):
    DRAFT = "Черновик"
    ORDERED = "Заказ"
    IN_PROGRESS = "В работе"
    READY = "Готов"
    DELIVERED = "Доставлен"
    ARCHIVED = "Архив"


ALLOWED_TRANSITIONS = {
    CakeStatus.DRAFT: {
        CakeStatus.ORDERED,
        CakeStatus.ARCHIVED,
    },
    CakeStatus.ORDERED: {
        CakeStatus.IN_PROGRESS,
        CakeStatus.DELIVERED,
    },
    CakeStatus.IN_PROGRESS: {
        CakeStatus.READY,
        CakeStatus.DRAFT,
    },
    CakeStatus.READY: {
        CakeStatus.DELIVERED,
        CakeStatus.ARCHIVED,
    },
    CakeStatus.DELIVERED: {
        CakeStatus.ARCHIVED,
    },
    CakeStatus.ARCHIVED: set(),
}


def can_transition(current, target):
    return target in ALLOWED_TRANSITIONS[current]


def transition(cake_status, target):
    if not can_transition(cake_status, target):
        raise ValueError(
            f"Переход из '{cake_status.value}' в '{target.value}' не допустим"
        )
    return target
