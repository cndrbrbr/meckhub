package io.github.cndrbrbr.meckhub;

import static org.junit.jupiter.api.Assertions.*;

import org.junit.jupiter.api.Test;

class BannerTest {

    @Test
    void gradientRunsFromStartToEndColor() {
        String s = Banner.gradient("ABC", 0xff0000, 0x0000ff);
        assertTrue(s.startsWith("§x§f§f§0§0§0§0§lA"), s);
        assertTrue(s.contains("§x§0§0§0§0§f§f§lC"), s);
        assertTrue(s.contains("§lB"));
    }

    @Test
    void scaleFitsWidth() {
        assertEquals(Banner.MAX_SCALE, Banner.scaleFor("VAPVP"));
        double s = Banner.scaleFor("SOFTSURVIVAL");
        assertTrue(s < Banner.MAX_SCALE && s >= Banner.MIN_SCALE);
        assertEquals(Banner.TARGET_WIDTH, 12 * 7 / 40.0 * s, 1e-9);
    }

    @Test
    void colorsFromGameColor() {
        Game g = new Game("x", "Inigresso", "", null, null, 0, "", null, "#7cf04a", java.util.Map.of(), null,
                new Banner(true, null, null, null));
        assertEquals("INIGRESSO", g.banner().textFor(g));
        assertTrue(g.banner().fromRgb(g) != g.banner().toRgb(g));
        Banner custom = new Banner(true, "Meck", "#112233", "#445566");
        assertEquals(0x112233, custom.fromRgb(g));
        assertEquals("MECK", custom.textFor(g));
    }
}
