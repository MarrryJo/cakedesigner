# === Stage 16: Просмотр истории ===
# Project: CakeDesigner
def format_cake_history(cake):
    layers = []
    for i, layer in enumerate(cake['layers'], 1):
        layers.append(f"Ярус {i}: {layer['diameter']} см, начинка: {layer['filling']}")
    history_line = f"{cake['name']} | {cake['diameter']} см | {cake['filling']} | {cake['price']} ₽"
    return history_line, layers
