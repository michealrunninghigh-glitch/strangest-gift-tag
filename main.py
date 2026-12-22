import os
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write('To: Grandpa. From: the hearing aid you "lost" in 2019. I hear perfectly. That\'s why you lost me.\n')
os.chmod("/output/entry.txt", 0o644)
