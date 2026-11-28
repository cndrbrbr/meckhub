# MeckLobby – `/lobby` auf allen Servern

- **MeckLobby-bungee** (BungeeCord, Java 21): auf dem Proxy von meckminecraft.de. `/lobby` verbindet von
  mc1–mc5 zur Lobby; wer schon in der Lobby ist, wird per `/hub` (MeckHub) zum Spawn gebracht.
  Liegt in `/bungee/plugins/` (Volume `bungee_data`), aktiv nach Neustart des Proxys.
- **MeckLobby-spigot** (Spigot 26.3): auf eigenständigen Servern (nc3 mc2–mc6, codefield). `/lobby` schickt per
  Minecraft-Transfer zu `meckminecraft.de:25565` (`config.yml`: host, port). Der Proxy muss Transfers annehmen
  (`reject_transfers: false`, Standard). Nicht auf nc3 mc1 (Forge 1.20.1 kennt keinen Transfer).

Bauen: `BUNGEE_JAR=<pfad zu BungeeCord.jar> ./build.sh` → `out/`.
