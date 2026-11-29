package dev.auro.astra;

import android.content.Context;
import android.util.AtomicFile;

import java.io.File;
import java.io.FileNotFoundException;
import java.io.FileOutputStream;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;

/**
 * The display calibration choice. The app's only part in calibration is this
 * one file in device-protected storage, which the root service reads; the
 * service alone touches the panel. Device-protected so that the service can
 * read it after a reboot, before the tablet is first unlocked.
 */
final class CalibrationStore {
    /** What the 60 Hz mode is matched to. {@code value} is the word the service knows it by. */
    enum Preset {
        MODERN("60", "Modern", "60.000", "Games, streams and video at 60.000 fps, including 32X in PicoDrive and N64 cores with 60 fps output."),
        NTSC("59.94", "NTSC", "59.940", "59.94 video, Beetle Saturn/PS1 at 480i, Dreamcast VGA or composite 480i in Flycast, and Wii/GameCube, PS2 or PSP near 59.94 fps. Close fit for NTSC Master System and Game Gear in Gearsystem."),
        GBA("gba", "GBA", "59.727", "Game Boy and Game Boy Color in Gambatte, GBA in mGBA, and Super Game Boy 2 in SameBoy near 59.7275 fps."),
        NES("nes", "NES", "60.099", "NTSC NES/Famicom in Nestopia and SNES/Super Famicom in Snes9x near 60.099 fps."),
        PROGRESSIVE("saturn", "Beetle progressive", "59.827", "NTSC 240p in Beetle Saturn, Beetle PSX or Flycast near 59.827 fps. Also fits Beetle PCE Fast and melonDS DS v1.4.0."),
        GENESIS("genesis", "Genesis / Mega Drive", "59.923", "NTSC Genesis / Mega Drive and Sega CD in Genesis Plus GX near 59.923 fps."),
        AES("aes", "Neo Geo AES", "59.599", "Geolith’s Neo Geo AES home console and tested CDZ disc output near 59.5995 fps."),
        MVS("mvs", "Neo Geo MVS", "59.183", "Close fit for Geolith’s Neo Geo arcade output near 59.186 fps. Occasional repeats remained in the scrolling test."),
        HANDHELD("nds", "Lynx / legacy DS", "59.898", "melonDS DS v1.1.8 and Atari Lynx titles that output near 59.898 fps in Handy’s 60 Hz setting.");

        final String value, label, hz, use;

        Preset(String value, String label, String hz, String use) {
            this.value = value;
            this.label = label;
            this.hz = hz;
            this.use = use;
        }

        static Preset of(String value) {
            for (Preset p : values()) if (p.value.equals(value)) return p;
            return null;
        }
    }

    static final class Choice {
        static final Choice DEFAULT = new Choice(false, Preset.MODERN);
        final boolean on;
        final Preset preset;

        Choice(boolean on, Preset preset) {
            this.on = on;
            this.preset = preset;
        }

        byte[] record() {
            return ((on ? "on " : "off ") + preset.value + "\n").getBytes(StandardCharsets.US_ASCII);
        }
    }

    private final AtomicFile file;

    CalibrationStore(Context context) {
        file = new AtomicFile(new File(context.createDeviceProtectedStorageContext().getFilesDir(),
                "panel-calibration.conf"));
    }

    /** The saved choice, or the default when none was ever saved. Throws when a saved one cannot be read. */
    Choice read() throws IOException {
        String line;
        try {
            line = new String(file.readFully(), StandardCharsets.UTF_8).trim();
        } catch (FileNotFoundException e) {
            if (file.getBaseFile().exists()) throw e;
            return Choice.DEFAULT;
        }
        int space = line.indexOf(' ');
        Preset preset = space < 0 ? null : Preset.of(line.substring(space + 1));
        String on = space < 0 ? "" : line.substring(0, space);
        if (preset == null || !(on.equals("on") || on.equals("off"))) throw new IOException("unrecognised record");
        return new Choice(on.equals("on"), preset);
    }

    /** Replaces the saved choice and reads it back; the old one stays if anything fails. */
    void write(Choice choice) throws IOException {
        byte[] record = choice.record();
        FileOutputStream out = null;
        try {
            out = file.startWrite();
            out.write(record);
            file.finishWrite(out);
            out = null;
            if (!Arrays.equals(record, file.readFully())) throw new IOException("readback differs");
        } finally {
            if (out != null) file.failWrite(out);
        }
    }
}
