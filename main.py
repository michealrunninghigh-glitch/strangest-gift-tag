import os
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write('To: my in-laws. From: the eggnog. Three cups of me, and he insulted your fruitcake. Forgive him. Blame me.\n')
os.chmod("/output/entry.txt", 0o644)
