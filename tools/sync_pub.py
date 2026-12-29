"""Hämtar lärarens publiceringsval från databasen och skriver docs/data/pub.json.
Körs av GitHub-flödet .github/workflows/publicering.yml."""
import json, sys, urllib.request
DB = "https://matte7b-c3b39-default-rtdb.europe-west1.firebasedatabase.app/pub/items.json"
PFX = "no9c~"
data = json.load(urllib.request.urlopen(DB, timeout=30)) or {}
hidden = sorted(e[len(PFX):].replace("~", "/").replace(",", ".") for e, v in data.items()
                if e.startswith(PFX) and v is False)
out = json.dumps({"hidden": hidden}, ensure_ascii=False, indent=1) + "\n"
path = "docs/data/pub.json"
try:
    old = open(path, encoding="utf-8").read()
except FileNotFoundError:
    old = ""
if old != out:
    open(path, "w", encoding="utf-8").write(out)
    print("Uppdaterad:", hidden)
else:
    print("Oförändrad")
