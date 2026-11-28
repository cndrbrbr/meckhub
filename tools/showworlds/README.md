# Show-Welten für die Lobby vorbereiten

Abenteuer-Maps (Zip-Downloads) für den Lobby-Server (Spigot 26.3 + Multiverse) aufbereiten:

- `cmdscan.py <welt>` – listet Befehlsblöcke, Selektoren (`@a`/`@e` treffen sonst auch die Lobby) und Karten-IDs.
- `prepare_worlds.py <quelle> <ziel>` – so wie am 2026-11-28 für 12 Droppers, Parkour Travel und THE CUBE benutzt:
  - alte Befehlssyntax (1.10) übersetzen: Positions-Selektoren `@p[x,y,z,r]`, `effect`, `particle`, `execute … detect`, Spielregelnamen;
    nacktes `@a` → `@a[distance=..300]` (nur die eigene Welt);
  - Karten-IDs um 1000 verschieben (Karten sind serverweit, die Lobby hat eigene 0–5) und die Kartendateien als
    `lobby-maps/<id>.dat` für `world/data/minecraft/maps/` ablegen;
  - Spielerdaten, Sperrdateien und Altlasten entfernen.
- `mca.py` – kleiner NBT-/Regionsdatei-Leser und -Schreiber (Python, ohne Abhängigkeiten).

Import auf dem Server: `mv import <welt> normal --no-adjust-spawn`, danach `mv modify <welt> set gamemode adventure` usw.
Für Parkour Travel zusätzlich `scoreboard objectives add Stage dummy "Level"`, `Stages dummy`, `Death_Count deathCount`.
`enable-command-block=true` muss in der server.properties der Lobby stehen.
