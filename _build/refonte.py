# Contenus réécrits des guides, regroupés par lots
REFONTE = {}
for _m in ("refonte_a", "refonte_b", "refonte_c", "refonte_d", "refonte_e"):
    try:
        REFONTE.update(__import__(_m).R)
    except ModuleNotFoundError:
        pass
