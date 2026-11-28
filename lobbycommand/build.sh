#!/bin/sh
# Baut beide Jars nach out/. Braucht docker; BungeeCord.jar aus dem bungee-Container
# (BUNGEE_JAR) und spigot-api aus ~/.m2.
set -e
cd "$(dirname "$0")"
API=$(ls ~/.m2/repository/org/spigotmc/spigot-api/26.3-R0.1-SNAPSHOT/spigot-api-26.3-*.jar | grep -v sources | head -1)
BUNGEE_JAR=${BUNGEE_JAR:-./BungeeCord.jar}
mkdir -p out
docker run --rm -v "$PWD":/d -v "$API":/api.jar:ro -v "$(realpath "$BUNGEE_JAR")":/bungee.jar:ro eclipse-temurin:25-jdk sh -c '
  set -e; cd /d
  rm -rf /tmp/b /tmp/s; mkdir -p /tmp/b /tmp/s
  javac --release 21 -cp /bungee.jar -d /tmp/b bungee/src/io/github/cndrbrbr/mecklobby/LobbyBungee.java
  cp bungee/bungee.yml /tmp/b/ && jar cf out/MeckLobby-bungee-1.0.0.jar -C /tmp/b .
  javac --release 25 -cp /api.jar -d /tmp/s spigot/src/io/github/cndrbrbr/mecklobby/LobbyTransfer.java
  cp spigot/plugin.yml spigot/config.yml /tmp/s/ && jar cf out/MeckLobby-spigot-1.0.0.jar -C /tmp/s .'
ls -la out
