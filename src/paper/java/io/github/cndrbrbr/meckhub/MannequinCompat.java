package io.github.cndrbrbr.meckhub;

import io.papermc.paper.datacomponent.item.ResolvableProfile;
import org.bukkit.entity.Mannequin;
import org.bukkit.profile.PlayerProfile;

/**
 * Mannequin-Aufrufe, die sich zwischen Spigot- und Paper-API unterscheiden.
 * Diese Fassung (src/paper) gilt für den Paper-Build; die Spigot-Fassung liegt in src/spigot.
 */
final class MannequinCompat {

    private MannequinCompat() {
    }

    /** Blendet den Untertitel („NPC“) unter dem Namen aus: bei Paper durch Entfernen. */
    static void hideDescription(Mannequin m) {
        m.setDescription(null);
    }

    /** Setzt den Skin. Auf Paper liefert Bukkit.createPlayerProfile immer ein Paper-Profil. */
    static void setSkin(Mannequin m, PlayerProfile profile) {
        if (profile instanceof com.destroystokyo.paper.profile.PlayerProfile pp) {
            m.setProfile(ResolvableProfile.resolvableProfile(pp));
        }
    }
}
