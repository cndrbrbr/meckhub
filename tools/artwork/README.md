# Pixel-Icons und Banner der Spiele

Erzeugt die Icons (32×32-Pixel-Art auf dunkler Kachel) und Banner (1600×400) aller Lobby-Spiele.

    python3 gen.py out            # SVGs: out/<spiel>-icon.svg, out/<spiel>-banner.svg
    cp shot.py out/ && docker run --rm -v "$PWD/out:/w" mcr.microsoft.com/playwright/python:v1.49.0-noble \
      bash -c 'pip install -q --break-system-packages playwright==1.49.0 && python3 /w/shot.py'   # PNGs

- `gen.py`: Zeichenfläche, die ersten fünf Motive (Inigresso, RoboFortress, BuildContest, WorldMystery, VaPvP), Banner-Layout.
- `motifs2.py`: die übrigen Lobby-Figuren (MeckTown, OnyxCraft, SoftSurvival, JavaScript, Schulcampus, Minion, 12 Droppers, Parkour Travel, THE CUBE).
- `motifs4.py`: CityBuild (meck mc4) und JavaScript Workshop (meck mc3).
- `teenbanner.py`: aktueller MeckMinecraft-Banner im Gaming-Look (Roboter mit Headset und Controller, Synthwave-Sonne, Join-Button) → `assets/banner.*` und klein im Kopf der Startseite; `techbanner.py`: die ruhigere technische Vorgängerversion; `teenicon.py`: das passende Icon (`assets/icon.*`, Profil-README, meckminecraft.de); `motifs3.py`: altes Insel-Icon.
- Akzentfarben wie auf der Servermap bzw. in der MeckHub-Konfiguration.

Verwendet in: `assets/` der Plugin-Repos (README), meckminecraft.de `images/icons/` (Servermap, Spiele-Seite)
und `images/spiele/` (Banner der Seite spiele.html), Profil-README (`logos/`).
