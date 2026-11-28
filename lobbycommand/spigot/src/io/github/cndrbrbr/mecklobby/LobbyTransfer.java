package io.github.cndrbrbr.mecklobby;

import org.bukkit.ChatColor;
import org.bukkit.command.Command;
import org.bukkit.command.CommandSender;
import org.bukkit.entity.Player;
import org.bukkit.plugin.java.JavaPlugin;

/**
 * /lobby auf eigenständigen Servern: schickt den Spieler per Minecraft-Transfer (ab 1.20.5)
 * zur Lobby von meckminecraft.de. Ziel in der config.yml (host, port).
 */
public final class LobbyTransfer extends JavaPlugin {

    @Override
    public void onEnable() {
        saveDefaultConfig();
    }

    @Override
    public boolean onCommand(CommandSender sender, Command cmd, String label, String[] args) {
        if (!(sender instanceof Player p)) {
            sender.sendMessage("Nur für Spieler.");
            return true;
        }
        String host = getConfig().getString("host", "meckminecraft.de");
        int port = getConfig().getInt("port", 25565);
        p.sendMessage(ChatColor.GRAY + "Zurück in die Lobby von " + host + " …");
        try {
            p.transfer(host, port);
        } catch (RuntimeException e) {
            p.sendMessage(ChatColor.RED + "Weiterleitung nicht möglich. Verbinde dich mit " + ChatColor.WHITE + host);
        }
        return true;
    }
}
