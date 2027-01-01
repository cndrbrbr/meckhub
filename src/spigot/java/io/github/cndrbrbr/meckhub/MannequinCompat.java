package io.github.cndrbrbr.meckhub;

import org.bukkit.entity.Mannequin;
import org.bukkit.profile.PlayerProfile;

/**
 * Mannequin-Aufrufe, die sich zwischen Spigot- und Paper-API unterscheiden.
 * Diese Fassung (src/spigot) gilt für die Spigot-Builds; die Paper-Fassung liegt in src/paper.
 */
final class MannequinCompat {

    private MannequinCompat() {
    }

    /** Blendet den Untertitel („NPC“) unter dem Namen aus. */
    static void hideDescription(Mannequin m) {
        m.setHideDescription(true);
    }

    /** Setzt den Skin (vollständig geladenes Profil). */
    static void setSkin(Mannequin m, PlayerProfile profile) {
        m.setPlayerProfile(profile);
    }
}
