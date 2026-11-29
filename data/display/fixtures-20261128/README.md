# Reproduce the November 28 console timing fixtures

These homebrews show a stripe or grid advancing at a known phase of the emulated video clock. The scene starts without controller input. Load a fixture with its listed libretro core and options. A core’s declared fps, its video callbacks, Android layer presentations and the panel’s physical refresh are separate measurements. [Core versions, Android binary hashes and options](core-settings.json) · [Device measurements and interpretation](../../../docs/console-timing.md)

## Build the fixtures

Run the commands below from this directory. Python 3 builds the `simple` group. The compiler examples used LLVM and LLD 20.1.8 with `clang`, `ld.lld`, `llvm-objcopy` and `llvm-mc` on PATH. The PC Engine CD build uses `ca65` and `ld65`. The output directories hold the generated media and intermediate files.

```sh
python3 build.py simple --out out/simple
python3 build.py gba --out out/gba
python3 build.py wonderswan --out out/wonderswan
```

| Group | Files to open | What to observe |
|---|---|---|
| Game Boy, Game Boy Color, GBA | `grid.gb`, `grid.gbc`, `astra-grid.gba` | Use Gambatte for GB/GBC and mGBA for GBA. Disable the external boot ROM. Each successive VBlank moves the stripe one pixel. |
| Super Game Boy | `grid.gb` | In SameBoy select Super Game Boy or Super Game Boy 2, enable the border and use the greyscale palette. Both runs use the identical Game Boy program. |
| NES, SNES | `astra-grid.nes`, `grid.sfc` | Nestopia and Snes9x in NTSC mode. The PPU scroll offset changes once per VBlank. For the 50.007 fps comparison, load `astra-pal.nes` in Nestopia with PAL forced. |
| Game Gear | `astra-scroll.gg` | Gearsystem auto-detects Game Gear. The program scrolls the tiled background continuously. |
| Virtual Boy | `astra-grid.vb` | Beetle VB in black-and-white anaglyph mode. Both eyes show the same moving stripe in the center band. |
| WonderSwan, WonderSwan Color | `astra-grid.ws`, `astra-grid.wsc` | Beetle WonderSwan emits one phase per callback with 60Hz Mode disabled. With it enabled, the repeating phase increments were 1, 1, 1, 2. |
| Atari Lynx | `astra-lynx-60.o`, `astra-lynx-75.o` | These are directly loadable BS93 RAM programs. The suffix selects the program’s LCD timer. Handy’s frontend refresh option independently selects 60 or 75. Compare phases after each core run. |
| Neo Geo AES, MVS | `aes/aes-grid.neo`, `mvs/mvs-grid.neo` | Place the generated `aes.zip` or `neogeo.zip` in a dedicated test system directory. Select the corresponding US system in Geolith and reload. Its synthetic reset vectors start the cartridge directly. |

The default GB, GBC and GBA builds leave the vendor logo field blank. Desktop Gambatte and mGBA produced the same repeating eight-phase motion with these direct-boot images. To reconstruct the **byte-identical captured cartridges**, supply the logo fields from your own cartridge headers. GB/GBC use 48 bytes starting at offset 0x104. GBA uses 156 bytes starting at offset 0x04. Header checksums are regenerated during the build.

```sh
python3 build.py simple --gb-header gb-logo-field.bin --out out/simple
python3 build.py gba --gba-header gba-logo-field.bin --out out/gba
```

### Nintendo 64 and PSP

The N64 grid uses libdragon’s open IPL3 compatibility loader. The PSP grid replaces the main routine of Libretro’s homebrew Cube Test, preserving its startup and syscall stubs. Build with the pinned IPL3 and the extracted `cube.elf`; the builder checks each input’s SHA-256. Mupen64Plus-Next used Angrylion with one thread, CXD4 and the cached interpreter. PPSSPP used software rendering and the interpreter. Those renderers expose the pixels used in the phase comparison. [libdragon IPL3](https://github.com/DragonMinded/libdragon/blob/e356bf3f56f7afbf7e5246329562f145965cfdfc/boot/bin/ipl3_compat.z64) · [Libretro Cube Test](https://buildbot.libretro.com/assets/cores/Sony%20-%20PlayStation%20Portable/Cube%20Test.zip)

```sh
python3 build.py n64 --ipl3 ipl3_compat.z64 --out out/n64
python3 build.py psp --cube cube.elf --out out/psp
```

The N64 build produces two cartridges. Use `astra-audio-grid.z64` to test audio-paced playback. It feeds a quiet stereo tone to the emulated Audio Interface DMA queue throughout the scrolling scene. On desktop, Mupen delivered 5,294,181 stereo sample frames over 7,200 video callbacks, about 735.3 per callback at 44,100 Hz. The original `astra-grid.z64` is the video-only control. It produced zero audio batches in 1,800 callbacks. With a desktop consumer accepting 44,100 stereo frames per second and no video throttle, the audio cartridge ran at 59.94 video callbacks/s over 20 seconds. The video-only control ran at 470.32 callbacks/s in the same harness. The PSP grid is silent, but PPSSPP delivered 5,297,280 zero-valued stereo sample frames in 7,200 video callbacks.

### PC Engine CD

Check out the pinned open-source diagnostic loader and put the cc65 tools on PATH. Load `positive/astra-disc.cue` in Beetle PCE Fast with its neighboring ISO and the generated `firmware/syscard3.pce` in a dedicated test system directory. The loader reads the grid program from disc into RAM, verifies its checksum, then runs it. The negative control changes one payload byte and should halt before the grid starts. The loader’s upstream MIT notice is copied beside the generated firmware. [Diagnostic loader source](https://github.com/mao2009/oss-pce-cd-bios/blob/2f319e155498f89a02ab7baf373ff5ca2b8924a9/tests/integration/ipl_loader_rom.s) · [cc65 revision](https://github.com/cc65/cc65/commit/2fa92f96007ef62a6b1a3d09a582f8330413e895)

```sh
git clone https://github.com/mao2009/oss-pce-cd-bios.git
git -C oss-pce-cd-bios checkout 2f319e155498f89a02ab7baf373ff5ca2b8924a9
python3 build.py pcecd --pce-source oss-pce-cd-bios --out out/pcecd
```

With all families under `out/` and both header fields supplied, the following verifies the measured media files. The generated Neo Geo startup archives contain only the original diagnostic vectors and auxiliary data. The bytes of each member match the test inputs. ZIP timestamps can differ.

```sh
(cd out && shasum -a 256 -c ../measured-media.sha256)
```

## Compare the motion

For software-rendered frames, sample an 8×8 patch starting at x = 60 and y = floor(height / 2). In each pixel, test blue above 128 in XRGB8888 or above 16 in RGB565’s five-bit blue field. Put the result at bit `8 * row + column` of a 64-bit signature. After warm-up, check consecutive signatures and compare each with the one eight callbacks earlier. A matching sequence establishes that the emulator generated those phases. To count panel holds, also collect panel pin timing and SurfaceFlinger timestamps over the same interval. The intentionally frame-converted WonderSwan case and mismatched Lynx timers have their own expected phase sequences. [Panel and presentation measurement methods](../../../docs/display.md)

## Public comparison scenes

Several captures used existing suites. Select the same region, video mode and scrolling scene for comparisons. The published sources retain their authors’ licenses.

| System | Scene and dependency |
|---|---|
| Atari Lynx | 42Bastian’s **Plasma 3.1** boots directly in Handy. Set Video Refresh Rate to 60, disable frameskip and LCD ghosting, and leave overclock at 1. The full image changed on all 28,799 desktop transitions, while the sampled patch changed 14,400 times. The byte-identical program has SHA-256 `d436d8154f2aea5a3ab47b2b074cd983a5096cfdf0f60f9388d9943a72d3165c`. [Author’s code and executable](https://github.com/42Bastian/lynx_hacking/tree/3cda2827016cc2a96192ecb60d2f430a78fa7eab/248b/plasma3.1) |
| Master System | Charles MacDonald’s Scroll Test Program v1.00 starts scrolling automatically. [SMS Power release](https://www.smspower.org/Homebrew/ScrollTestProgram-SMS) |
| Genesis / Mega Drive | Artemio Urbina’s 240p Test Suite v1.22, Video Tests → Grid Scroll Test at 320×224. [Libretro distribution](https://buildbot.libretro.com/assets/cores/Sega%20-%20Mega%20Drive%20-%20Genesis/240pTestSuite-MD_Genesis-latest.zip) |
| Sega CD | 240p Test Suite USA 1.17, Grid Scroll Test. Genesis Plus GX requires a compatible user-supplied USA BIOS. [Version 1.17](https://sourceforge.net/projects/testsuite240p/files/OldFiles/Sega_Genesis-MegaDrive-SegaCD_MegaCD/240p_Sega-MegaCD_EUJ-1.17.zip/download) · [Core BIOS hashes](https://docs.libretro.com/library/genesis_plus_gx/#bios) |
| 32X | Dasutin’s 240p Test Suite 1.0, Video Tests → Grid Scroll Test in PicoDrive. [32X release](https://github.com/Dasutin/32X240pTestSuite/releases/tag/v1.0) |
| Neo Geo CDZ | In Geolith 0.5.0, open the cue sheet from the three-track Neo Geo CD 240p Test Suite v0.95 (March 14, 2023), with the ISO and both WAV files beside it. Select CDZ and US region. Press Start, then choose Video Tests → Grid Scroll Test. Use your own compatible CDZ BIOS archive. The downloaded suite archive has SHA-256 `d4b199acb38824eefdb7beb0371e973b544287ffa5283550d4a4fa20ccd435e2`. [Author’s disc](https://junkerhq.net/240pTestSuite/NeoGeo/240pTestSuite-NeoGeo-CD-latest.zip) · [Geolith system files](https://github.com/libretro/geolith-libretro/blob/f91bfdee1e821c4078cea68187f72d7ee0f59d1b/README) |
| Saturn | Saturn 240p Test Suite v0.3 beta 8, Grid Scroll Test at one pixel per update. Compare NTSC 240p, 480i and a mode transition. Supply the BIOS required by Beetle Saturn. [Test disc](https://www.segasaturnshiro.com/wp-content/uploads/2025/11/240pTestSuite_Saturn_0_3_beta_8.zip) · [Core requirements](https://docs.libretro.com/library/beetle_saturn/#bios) |
| Dreamcast | 240p Test Suite 1.25, Grid Scroll Test. Record VGA 480p or composite 240p/480i explicitly. Flycast used HLE BIOS and NTSC broadcast. [Artemio’s releases](https://artemiourbina.itch.io/240p-test-suite) |
| PlayStation | The public 19122020 suite offers an independent grid scene. The device’s per-VBlank progressive/interlaced probes also used custom raster code; the public suite alone produces a different frame sequence. [PS1 release](https://github.com/filipalac/240pTestSuite-PS1/releases/tag/19122020) · [Beetle PSX OpenBIOS](https://github.com/libretro/beetle-psx-libretro/tree/b76bfc5f3ea1e4894aa4dda5682cb3326d977921/deps/openbios) |
| PC Engine | Use the 320×240 grid in the HuCard suite. The public CD suite uses the System Card API and requires compatible user-supplied firmware. The diagnostic disc above has its own loader. [HuCard suite](https://buildbot.libretro.com/assets/cores/NEC%20-%20PC%20Engine%20SuperGrafx/240pTestSuite-PCE_TG16-HuCard-latest.zip) · [CD suite](https://buildbot.libretro.com/assets/cores/NEC%20-%20PC%20Engine%20-%20TurboGrafx%2016/240pTestSuite-PCE_TG16-CDROM-latest.zip) |

The repository license covers the original source here except where a fixture carries a CC0 dedication. The external loaders, test suites and SDK startup code retain their respective upstream terms. [Project license](../../../LICENSE)
