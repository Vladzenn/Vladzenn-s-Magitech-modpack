package magitech.compat;

import net.neoforged.fml.common.Mod;

/**
 * Magitech Compat: small client-side fixes between mods in the Magitech pack.
 * The work is done by mixins (see the {@code magitech_compat*.mixins.json} configs); this class only registers the mod.
 */
@Mod(MagitechCompat.MOD_ID)
public final class MagitechCompat {
    public static final String MOD_ID = "magitech_compat";

    public MagitechCompat() {
    }
}
