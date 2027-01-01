<p align="center"><img src="assets/banner.png" alt="MeckMinecraft: Zocken, Bauen, Coden – Join: meckminecraft.de" width="100%"></p>

# <img src="assets/icon.png" alt="" width="40" align="center"> MeckHub

Eingangswelt für den Lobby-Server: Spielfiguren (Mannequins) und ein Kompass-Menü führen zu den Spielen.

| Die Spielfiguren | Brunnen mit Toad in der alten Lobby |
|---|---|
| ![Acht Spielfiguren auf Podesten im Halbkreis um den Spawn, über jeder ein Schild mit Name, Beschreibung und Spielerzahl](scrnshts/2026-11-14_13.41.05.png) | ![Weg durch die alte Lobby zum blauen Brunnen mit Toad-Figur, Fesselballon im Hintergrund](scrnshts/2026-11-14_13.43.34.png) |

*Echte Screenshots aus der Lobby von meckminecraft.de: links die neue Insel mit den Figuren
(Minion, MeckTown, BuildContest, OnyxCraft, Inigresso, SoftSurvival, JavaScript, Schulcampus),
rechts die alte Lobby „SpawnHub“, die über die Brücke angebunden ist.*

- `server:<name>` – Server im eigenen BungeeCord-Netz (Plugin-Nachricht „Connect“)
- `transfer:<host>:<port>` – Server auf anderen Rechnern über den Minecraft-Transfer (ab 1.20.5,
  Zielserver braucht `accepts-transfers=true`)
- `world:<name>` – Welt auf demselben Server (z. B. Multiverse)

Über jeder Figur: Name, Beschreibung, Spieler online (Server-List-Ping alle 10 s). Darüber ein großes Titelbanner (Spielname mit Farbverlauf aus `farbe`, 3D-Kante, Spielsymbol `icon` obendrauf); abschaltbar oder anpassbar je Spiel mit `banner: {an: false}` bzw. `banner: {text: …, von: "#rrggbb", bis: "#rrggbb", breite: 3}`. In der Eingangswelt:
Abenteuermodus, kein Schaden/Hunger, Fall ins Leere → Spawn, Kompass in der Schnellleiste.

**Bauwelten** (`bauwelten:` in der config): Wer `meckhub.bauen.<welt>` oder `meckhub.bauen.*` hat,
baut dort im Kreativmodus; alle anderen schauen nur zu (Abenteuer, Fliegen, nichts verändern).
Steht die Lobby selbst in `bauwelten`, braucht man dort `meckhub.lobby.bauen` (nur Admins); Builder sind in
der Lobby im Abenteuermodus, WorldEdit-Befehle und -Werkzeuge sind für sie gesperrt.

Befehle: `/hub` (Spawn), `/hub menue`, Admin: `/hub setspawn`, `/hub figur <spiel> [entfernen]`,
`/hub liste`, `/hub reload`. Spiele, Skins, Ausrüstung und Haltung (`haltung: stehend|geduckt|sitzend|liegend`) in `config.yml`, Orte in `orte.yml`.

Bauen:

```
docker run --rm -v $PWD:/src -v /root/.m2:/root/.m2 -w /src \
  maven:3.9-eclipse-temurin-25 mvn -q -B package [-Pspigot-26.4 | -Ppaper-26.4]
```

| Profil | Server | Jar |
|---|---|---|
| (keins) | Spigot 26.3 | `target/meckhub-<version>.jar` |
| `-Pspigot-26.4` | Spigot 26.4 / 26.4.1 | `target/meckhub-<version>-spigot26.4.jar` |
| `-Ppaper-26.4` | Paper 26.4 (gebaut gegen `paper-api` 26.4.build.71-alpha) | `target/meckhub-<version>-paper26.4.jar` |

Spigot und Paper haben für Mannequins verschiedene Methoden (Skin, Untertitel). Diese Aufrufe stehen in
`MannequinCompat`, je einmal in `src/spigot/java` und `src/paper/java`; das Profil wählt die passende Fassung.
Fertige Jars gibt es unter [Releases](https://github.com/cndrbrbr/meckhub/releases).
