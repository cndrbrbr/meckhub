package io.github.cndrbrbr.mecklobby;

import net.md_5.bungee.api.ChatColor;
import net.md_5.bungee.api.CommandSender;
import net.md_5.bungee.api.chat.TextComponent;
import net.md_5.bungee.api.config.ServerInfo;
import net.md_5.bungee.api.connection.ProxiedPlayer;
import net.md_5.bungee.api.plugin.Command;
import net.md_5.bungee.api.plugin.Plugin;

/** /lobby auf dem BungeeCord-Proxy: von jedem Server des Netzes zurück in die Lobby. */
public final class LobbyBungee extends Plugin {

    static final String LOBBY = "lobby";

    @Override
    public void onEnable() {
        getProxy().getPluginManager().registerCommand(this, new Command("lobby") {
            @Override
            public void execute(CommandSender sender, String[] args) {
                if (!(sender instanceof ProxiedPlayer p)) {
                    sender.sendMessage(new TextComponent("Nur für Spieler."));
                    return;
                }
                ServerInfo lobby = getProxy().getServerInfo(LOBBY);
                if (lobby == null) {
                    p.sendMessage(new TextComponent(ChatColor.RED + "Die Lobby ist gerade nicht erreichbar."));
                    return;
                }
                if (p.getServer() != null && p.getServer().getInfo().equals(lobby)) {
                    p.chat("/hub"); // schon in der Lobby: MeckHub bringt zum Spawn
                    return;
                }
                p.sendMessage(new TextComponent(ChatColor.GRAY + "Zurück in die Lobby …"));
                p.connect(lobby);
            }
        });
    }
}
