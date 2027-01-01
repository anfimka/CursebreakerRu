"""Проверка русификатора без запуска DLL и установки игры."""
from pathlib import Path
from collections import Counter
import hashlib
import json
import re

base = Path(__file__).resolve().parents[1] / "dist/CursebreakerRu"


def load(path):
    rows = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=list)
    data = dict(rows)
    if not data or len(rows) != len(data) or not all(isinstance(s, str) and s.strip() for s in data.values()):
        raise ValueError(f"{path}: пустой перевод или повтор ключа")
    return data


dll = (base / "CursebreakerRu.dll").read_bytes()
if hashlib.sha256(dll).hexdigest() != "c32aca11088883d85827225ea0e90f4325eab2ce2ba80ce58c55fc54c7c9a716":
    raise ValueError("Изменилась исходная DLL. Проверьте версию плагина.")
game = load(base / "ru_localization.json")
if len(game) < 24532:
    raise ValueError("Неполный словарь игры")
print(f"Игра: {len(game)} записей")
schema = json.loads(Path(__file__).with_name("keys.json").read_text(encoding="utf-8"))
for name, keys in schema.items():
    values = load(base / "Mods" / name)
    if values.keys() != keys.keys():
        raise ValueError(f"{name}: {values.keys() ^ keys.keys()}")
    for key, text in values.items():
        if Counter(re.findall(r"\{\d+(?:[^}]*)\}|</?[^>]+>|\n", text)) != Counter(keys[key]):
            raise ValueError(f"{name}: разметка или подстановки в {key}")
        text.format(*range(16))
    print(f"{name}: {len(keys)}")
