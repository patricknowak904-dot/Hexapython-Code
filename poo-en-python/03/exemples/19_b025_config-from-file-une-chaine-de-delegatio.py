# Exemple 19 — Config.from_file : une chaîne de délégations
# Sortie attendue :
# localhost 8080

import json, os, tempfile

class Config:
    def __init__(self, hote, port):
        if not 0 < port < 65536:
            raise ValueError(f"port hors limites : {port}")
        self.hote, self.port = hote, port

    @classmethod
    def from_dict(cls, d):
        return cls(d.get("hote", "localhost"), int(d["port"]))

    @classmethod
    def from_file(cls, chemin):
        with open(chemin, encoding="utf-8") as f:
            return cls.from_dict(json.load(f))

with tempfile.TemporaryDirectory() as dossier:
    chemin = os.path.join(dossier, "app.json")
    with open(chemin, "w", encoding="utf-8") as f:
        json.dump({"port": "8080"}, f)
    cfg = Config.from_file(chemin)

print(cfg.hote, cfg.port)
