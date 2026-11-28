package io.github.cndrbrbr.meckhub;

import java.util.Locale;

/**
 * Großes Titelbanner über einer Figur: Text mit Farbverlauf (von → bis). Ohne Bukkit, damit testbar.
 *
 * @param text Bannertext, null = Spielname in Großbuchstaben
 * @param from Startfarbe "#rrggbb", null = aus der Spielfarbe aufgehellt
 * @param to   Endfarbe "#rrggbb", null = aus der Spielfarbe abgedunkelt
 * @param width Zielbreite in Blöcken, 0 = Standard ({@link #TARGET_WIDTH})
 */
public record Banner(boolean enabled, String text, String from, String to, double width) {

    /** Breite des Banners in Blöcken, an die die Schrift angepasst wird. */
    static final double TARGET_WIDTH = 4.6;
    static final double MAX_SCALE = 3.2;
    static final double MIN_SCALE = 1.4;

    public String textFor(Game g) {
        return (text == null || text.isBlank() ? g.name() : text).toUpperCase(Locale.GERMAN);
    }

    /** Text mit Farbverlauf je Zeichen im Spigot-Hexformat (§x§r§r§g§g§b§b), fett. */
    public static String gradient(String text, int fromRgb, int toRgb) {
        StringBuilder sb = new StringBuilder();
        int n = text.length();
        for (int i = 0; i < n; i++) {
            double t = n <= 1 ? 0 : i / (double) (n - 1);
            int rgb = mix(fromRgb, toRgb, t);
            sb.append(hex(rgb)).append("§l").append(text.charAt(i));
        }
        return sb.toString();
    }

    static String hex(int rgb) {
        String h = String.format("%06x", rgb & 0xffffff);
        StringBuilder sb = new StringBuilder("§x");
        for (char c : h.toCharArray()) sb.append('§').append(c);
        return sb.toString();
    }

    static int mix(int a, int b, double t) {
        int r = (int) Math.round(((a >> 16) & 255) + t * (((b >> 16) & 255) - ((a >> 16) & 255)));
        int g = (int) Math.round(((a >> 8) & 255) + t * (((b >> 8) & 255) - ((a >> 8) & 255)));
        int bl = (int) Math.round((a & 255) + t * ((b & 255) - (a & 255)));
        return (r << 16) | (g << 8) | bl;
    }

    /** Farbe aufhellen (f > 0) oder abdunkeln (f < 0), f in [-1, 1]. */
    static int shade(int rgb, double f) {
        return f >= 0 ? mix(rgb, 0xffffff, f) : mix(rgb, 0x000000, -f);
    }

    static int parse(String hex, int fallback) {
        if (hex == null) return fallback;
        String h = hex.startsWith("#") ? hex.substring(1) : hex;
        return h.matches("[0-9a-fA-F]{6}") ? Integer.parseInt(h, 16) : fallback;
    }

    public int fromRgb(Game g) {
        int base = parse(g.color(), 0xffffff);
        return parse(from, shade(base, 0.35));
    }

    public int toRgb(Game g) {
        int base = parse(g.color(), 0xffffff);
        return parse(to, shade(base, -0.35));
    }

    /**
     * Skalierung, damit der Text etwa {@link #TARGET_WIDTH} Blöcke breit wird. Fette Minecraft-Schrift:
     * ca. 7 Pixel je Zeichen, 40 Pixel = 1 Block bei Skalierung 1.
     */
    public static double scaleFor(String text) {
        return scaleFor(text, TARGET_WIDTH);
    }

    public static double scaleFor(String text, double width) {
        double target = width > 0 ? width : TARGET_WIDTH;
        double widthAt1 = Math.max(1, text.length()) * 7 / 40.0;
        double min = Math.min(MIN_SCALE, target / widthAt1);
        return Math.max(min, Math.min(MAX_SCALE, target / widthAt1));
    }

    public double scaleFor(Game g) {
        return scaleFor(textFor(g), width);
    }
}
