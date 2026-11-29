# Werkzeuge (einmalig, nicht Teil des Plugins)

- `inselbau/Bau.java` – hat am 14.11.2026 den Rohbau der Eingangsinsel in SpawnHub gesetzt
  (Mitte x −15 / z 0, Boden y 62, Radius 24, 7 Podeste, Brücke nach Norden zur alten Lobby)
  und dabei `orte.yml` mit Spawn und Figurplätzen geschrieben. Lief auf einer Kopie der Welt.
- `spieleplattform/plattform.py` – erzeugt die Befehle für die Spiele-Plattform östlich der Insel (29.11.2026):
  runde Plattform Mitte x 37 / z 0, Boden y 62, Radius 16, Brücke vom Inselrand (Öffnung in der Mauer, Weg ab x 2),
  Figurenplätze auf einem Halbkreis im Osten (Radius 10,5; Winkel ±15, ±45, ±75, ±105 ab Osten), belegt:
  robofortress (+15) und vapvp (−15). Ausgabe `bau.mcfunction` (Befehle einzeln per RCON gesendet, vorher
  `forceload add -16 -32 63 31`) und `plaetze.txt` mit Koordinaten/Blickrichtung für `orte.yml`.
  `vapvp-aufbau-alt.txt`: Blockliste des selbst gebauten VaPvP-Aufbaus vom alten Inselplatz (x −27..−24, z −8..−4),
  am 29.11.2026 um 180° gedreht auf die Plattform versetzt (x 46..49, z −5..−1, Wand im Osten bei x 49).
- `mapshot/Mapshot.java` – zeichnet Draufsichten einer Welt als PNG (Kartenfarben, Höhenschattierung);
  Bereiche aus `plugins/mapshot.txt`: `name x0 z0 x1 z1 schritt`.

Beide als kleines Plugin mit eigener plugin.yml auf einem Wegwerf-Server laufen lassen
(spigot.yml `timeout-time` hochsetzen, sonst bricht der Watchdog ab).
