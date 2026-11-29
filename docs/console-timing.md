# Which 60 Hz preset fits my emulator?

Choose the rate your core delivers for the loaded title, region and settings.
You make the selection in the Display pane. Changing the game, core or
video mode keeps the saved selection. Check that Android selects 60 Hz
in the game, using the Game Space overlay if needed.

Release 0.4.2 offers **Modern 60.000**, **NTSC 59.940**, **GBA 59.727**
and **NES 60.099 Hz**. The development build adds **Beetle progressive
59.827 Hz**, **Genesis / Mega Drive 59.923 Hz**, **Neo Geo AES 59.599 Hz**, **Neo Geo MVS 59.183 Hz** and **Lynx / legacy DS 59.898 Hz** on the NP05J running
11.0.8MR1. All nine have been measured at the panel timing pin on that
firmware. The table gives the gameplay evidence separately. [Measured panel rates](display.md#the-panels-real-refresh-rates)

| Workload | Where to start | Evidence and limits |
| --- | --- | --- |
| Master System / Game Gear | **NTSC**, approximate | Gearsystem declared 59.922743 fps on both desktop fixtures. On Android, Master System ran at 59.952 updates/s and Game Gear at 59.9543. Game Gear had zero long holds on NTSC, with two more callbacks than layer presentations in 126 s. PAL Master System is around 49.70. [Gearsystem](https://docs.libretro.com/library/gearsystem/#geometry-and-timing) |
| Genesis / Mega Drive and Sega CD | **Genesis / Mega Drive** for NTSC Genesis Plus GX near 59.923 fps. **NTSC** is the closest choice in 0.4.2. | The scrolling test showed zero extra-refresh holds in two runs of at least five minutes on 59.923 Hz. The US Sega CD grid in the same core delivered 59.9237 updates/s, with zero long holds over 129 s on this preset. [Follow-up measurements](#genesis-and-melonds-ds-follow-up), [Genesis Plus GX](https://github.com/libretro/Genesis-Plus-GX/blob/master/libretro/libretro.c) |
| Sega 32X | **Modern** for measured PicoDrive NTSC 60.000 output | The 32X grid delivered 59.9996 updates/s. Every presentation lasted one refresh on Modern over 125 s. The tested Genesis and Sega CD grids use a different core and rate. [Replay the 32X test](../data/display/fixtures-20261128/README.md#public-comparison-scenes) |
| Dreamcast | **NTSC** for tested Flycast VGA 480p and composite 480i. **Beetle progressive** for tested composite 240p | Astra Flycast delivered 59.9432 callbacks/s on VGA 480p and 59.8244 on composite 240p, with one refresh per layer presentation on the respective presets. Composite 480i delivered 59.9413 callbacks/s and 7,688 one-refresh intervals on NTSC. Desktop Flycast declared 59.945300 after a live switch to 480i, then 59.826628 after restoring the same 640×480 scene. [Flycast](https://github.com/flyinghead/flycast/blob/master/shell/libretro/libretro.cpp) |
| NAOMI | Check the title and scene | Flycast’s *Crazy Taxi* attract mode held the same 59.793771 fps declaration across 10,500 desktop updates at 640×480. Its Astra factory-panel run averaged 59.6253 callbacks/s, ranging from ~58.83 to 59.88 across five-second windows. At 59.827 Hz the same scene averaged 59.6217 callbacks/s, with 26 long holds in 125 s vs 80 in 125 s on factory timing. With frontend rate matching on the same preset, the scene averaged 59.7717 callbacks/s and had seven long holds in 125 s. These results apply to this replay. |
| Saturn | **Beetle progressive** for measured NTSC 240p in the development build. **NTSC** for measured 480i. | The core declares 59.826503 NTSC and 49.920128 PAL. Yabause documents 60/50, so start with **Modern** for verified 60.000 output there. [Beetle Saturn source](https://github.com/libretro/beetle-saturn-libretro/blob/7126d65b83b65b4316736434ecca2f5ff4f1a3dd/libretro.c#L1793-L1837), [Yabause](https://docs.libretro.com/library/yabause/#geometry-and-timing) |
| Game Boy / Game Boy Color / GBA | **GBA** near 59.7275 | The GB and GBC scrolling grids each had zero long holds on GBA over 124 s in Gambatte. The GBA scrolling test in mGBA showed 70 extra refreshes on factory timing in 128 seconds and zero on GBA in 125 seconds. [Gambatte](https://docs.libretro.com/library/gambatte/#geometry-and-timing), [mGBA](https://github.com/mgba-emu/mgba/blob/master/src/platform/libretro/libretro.c) |
| Super Game Boy | Try **GBA** for SameBoy's Super Game Boy 2. The original Super Game Boy has no exact choice here. | On desktop, SameBoy 1.0.5 reported 59.727501 fps for SGB2, 61.167891 for NTSC SGB1 and 60.609962 for PAL SGB1 on the same moving GB test with a border. On the Astra, SGB2 had no long holds on GBA in 125 s. NTSC SGB1 on NES also had no long holds, but produced 95 more callbacks than presentations in 89 s. These are the core's handheld outputs. |
| NES / Famicom, SNES / Super Famicom | **NES** near 60.099 | Nestopia and Snes9x document 60.098814 and 60.098812 for NTSC. The Nestopia fixture showed 22 two-refresh holds on factory timing and zero on NES across two 125-second captures. The Snes9x NTSC grid delivered 60.0994 callbacks/s on NES, each presented for one refresh. bsnes and Mesen also ran the SNES and NES grids on NES with every presentation lasting one refresh for 126 seconds each. Their callbacks came about 0.005 per second slower than the panel, which would add roughly one repeated frame every three to four minutes if it persisted. None occurred in these captures. Mesen’s documentation lists a nominal 60, but the tested Android build logged 60.10. [Nestopia](https://docs.libretro.com/library/nestopia/#geometry-and-timing), [Snes9x](https://docs.libretro.com/library/snes9x/#geometry-and-timing), [Mesen](https://docs.libretro.com/library/mesen/#geometry-and-timing) |
| GameCube / Wii | **NTSC** for the measured Super Mario Galaxy setup. **Modern** for verified 60.000 | Standalone Dolphin derives refresh from the emulated video interface. Dolphin-libretro documents 60/50. [Galaxy measurements](results.md#an-emulator-on-the-ntsc-choice), [Dolphin](https://github.com/dolphin-emu/dolphin/blob/master/Source/Core/Core/HW/VideoInterface.cpp), [Dolphin-libretro](https://docs.libretro.com/library/dolphin/#geometry-and-timing) |
| PS2 / PSP | Try **NTSC** at ~59.94 video or ~29.97 paced across two refreshes | The Astra measurements include PS2 *Shadow of the Colossus*. A PPSSPP-libretro scrolling test with software rendering produced 59.9401 updates/s and zero long holds on NTSC in 125 s. The core divides 60/1.001 by swap interval. Check the installed standalone or core build. [PS2 results](results.md#an-emulator-on-the-ntsc-choice), [PCSX2](https://github.com/PCSX2/pcsx2/blob/master/pcsx2/Docs/PCSX2_FAQ.md), [PPSSPP-libretro](https://github.com/hrydgard/ppsspp/blob/master/libretro/libretro.cpp) |
| PS1 / PC Engine, TurboGrafx-16 and CD | **Beetle progressive** for Beetle PSX NTSC progressive with core-reported FPS set to auto-toggle, and for the tested Beetle PCE Fast HuCard and diagnostic CD. **NTSC** for PSX interlaced near 59.940 | Both progressive fixtures went from 15 extra-refresh holds on NTSC to zero on the new preset in roughly two minutes each. The PCE CD diagnostic loaded its grid from an actual disc sector and delivered 59.8258 updates/s, with zero long holds on Beetle progressive. Corrupting one payload byte prevented rendering in the desktop control. Commercial CD titles still need their own test. [Beetle PSX](https://docs.libretro.com/library/beetle_psx/#geometry-and-timing), [Beetle PCE FAST](https://docs.libretro.com/library/beetle_pce_fast/#geometry-and-timing) |
| N64 | **Modern** for a verified 60.000 output | Mupen64Plus-Next declares 60.000 for this NTSC test. A silent grid without an active audio track or VSync ran at 317% speed. Enabling VSync paced it at 59.9988 callbacks/s with zero long holds. A grid using the emulated audio interface had seven long holds in 124 s with VSync off. With frontend rate matching, the same grid delivered 59.9979 callbacks/s on Modern with zero long holds. Check emulator speed and sync options. [Mupen64Plus-Next](https://github.com/libretro/mupen64plus-libretro-nx/blob/master/libretro/libretro.c) |
| Nintendo DS | **Beetle progressive** for melonDS DS v1.4.0. **Lynx / legacy DS** for v1.1.8 on 11.0.8MR1 | melonDS DS changed its timing declaration between v1.1.8 and v1.4.0. DeSmuME documents 60. [melonDS DS timing correction](https://github.com/JesseTG/melonds-ds/commit/f625bd5748080e65812a39d99a8a2e648b7e1374), [DeSmuME](https://docs.libretro.com/library/desmume/#geometry-and-timing) |
| Neo Geo AES / CD | **Neo Geo AES** for Geolith AES and the tested US CDZ disc | Geolith declares 59.599484 fps for AES and Neo Geo CD. The AES scroll had 16 two-refresh holds in 128 s on GBA and zero on the AES timing in two five-minute runs. The US CDZ three-track test disc went from 16 long holds on GBA to zero across 7,490 intervals on AES, with one more layer presentation than core callback. Other CD loaders and commercial discs remain untested. [Geolith](https://docs.libretro.com/library/geolith/#geometry-and-timing) |
| Neo Geo MVS | **Neo Geo MVS** for Geolith arcade at close to native speed. For the smoothest spacing observed, use **GBA** with frontend rate matching. | Geolith declares 59.185606 fps. With independent clocks, MVS reduced long holds from 69 in 126 s on GBA to 36 in 605 s and 17 in 306 s. Rate matching on GBA showed zero long holds in 126 s at ~0.91% faster than declared. On MVS it showed 19 in 304 s at ~0.11% slower. [Geolith](https://docs.libretro.com/library/geolith/#geometry-and-timing) |
| Atari Lynx | **Lynx / legacy DS** for tested Handy programs delivering ~59.898 fps with its Video Refresh Rate set to 60. **Modern** fits verified 60.000 output. | The scrolling grid and *Plasma 3.1* each dropped from seven long holds on Genesis to zero on 59.898 Hz across five-minute runs. Frontend rate matching on Modern also gave zero holds on the grid at ~60.000 fps. The native ~75 Hz test exceeded Modern by 978 callbacks in 65 s with Handy set to 75. [Handy](https://docs.libretro.com/library/handy/#core-options) |
| Android / Switch / streaming / video | **Modern** for verified 60.000 output, **NTSC** for 60000/1001 | Check the app, host and content. Calibrated 120 Hz gives two refreshes per 60.000 fps frame. A 59.940 fps source still drifts. [Video measurements](display.md#measured-and-not-measured) |
| PAL / arcade / Virtual Boy | No general exact match | A PAL-marked NES test with Nestopia forced to PAL delivered 50.0057 updates/s and had 647 two-refresh holds in 65 s on Modern. Beetle VB delivered 50.2717 updates/s and had 629 two-refresh holds in 65 s on Modern. No available mode is a clean multiple of either. Check arcade timing by game and board. [Beetle VB](https://github.com/libretro/beetle-vb-libretro/blob/d5ae54c/libretro.cpp) |
| WonderSwan / WonderSwan Color | No exact match for native 75.472 fps | With **60Hz Mode** off, the monochrome test produced 75.4748 callbacks/s on the Astra, 1,009 more callbacks than presentations in 65 s on Modern. Turning it on declared 60.377358 fps and omitted every fifth native step on both test cartridges. Retiming a display cannot recover those steps. [Core option](https://github.com/libretro/beetle-wswan-libretro/blob/4b01295/libretro_core_options.h#L432), [rate calculation](https://github.com/libretro/beetle-wswan-libretro/blob/4b01295/libretro.c) |

## What is still untested?

| Coverage on the measured Astra | What the evidence supports |
| --- | --- |
| Compared on the device | 60.000 and 59.940 video, Wii Super Mario Galaxy, PS2 Shadow of the Colossus, NTSC Master System and Genesis, Beetle Saturn/PSX progressive and interlaced, a Beetle PCE Fast HuCard, and melonDS DS v1.4.0 and v1.1.8. Each result applies to the listed setup. |
| Scrolling fixtures and commercial play | mGBA and Nestopia have factory comparisons. Single-preset checks include Gambatte GB/GBC, Snes9x, bsnes, Mesen, Gearsystem Game Gear, Genesis Plus GX Sega CD, PicoDrive 32X, Flycast Dreamcast and PPSSPP. These measure cadence in a specific scene. The Dreamcast and PSP governor benchmarks measure performance in commercial games. |
| Extensions and other configurations | Check other titles and configurations individually, especially arcade boards, N64 TV standards, further DS cores and commercial CD games. |
| Different panel rates | PAL variants around 50 Hz, Virtual Boy around 50.27 Hz, native WonderSwan around 75.47 Hz and arcade boards with their own clocks need separate panel qualification before adding a rate. |

melonDS DS v1.1.8 and the tested Lynx programs share the 59.898 Hz choice.
The tested v1.4.0 DS build fits Beetle progressive. Both
builds produced 6,564,727 stereo samples in 12,000 emulated frames on desktop,
but the requested audio clock changed from 32,768 Hz to 32,728.498 Hz.
[Upstream timing correction](https://github.com/JesseTG/melonds-ds/commit/f625bd5748080e65812a39d99a8a2e648b7e1374)

For a new test, record the exact core and version, title, region, output
mode, sync settings and a repeatable scene with visible movement.

## Representative core captures

On November 28, 2026, the NP05J on 11.0.8MR1 ran RetroArch 1.22.2 in Game Space Rise with Android at 60 Hz. Unless a row specifies rate matching, audio sync was on, VSync and dynamic audio rate control were off, maximum timing skew was zero and swap interval was one. The rate-matching controls enabled VSync and dynamic audio rate control, kept swap interval one and allowed a maximum timing skew of 0.05. The GBA and NES test cartridges scroll a grid one pixel per emulated vertical blank. Desktop mGBA 0.11-212 (7a12d6d) used direct boot, and Nestopia 2.0.0 (349bc90) used forced region with its NTSC filter disabled. On Android, an 8×8 pixel patch tracked the grid phases. The fixture companion gives the media, core options and binary hashes. The commercial Wii and PS2 comparisons used their own scenes. [Rebuild or replay the fixtures](../data/display/fixtures-20261128/README.md) · [Game measurements](results.md#an-emulator-on-the-ntsc-choice)

The declared fps is the desktop core’s declared rate for the listed scene and configuration. Android’s startup log can report a provisional value. For example, Flycast logged 59.83 fps when launching the VGA test. Callbacks/s is the observed Android video output. The panel rate is the mean of rising- and falling-edge fits from two timing-pin windows for each selection. A hold is one interval where the same layer presentation lasted more than one panel refresh. Source − presents counts core video callbacks minus SurfaceFlinger layer presentations in the same window. A difference of one can come from an update queued at an endpoint. A hardware-rendered callback supplies a timestamp without readable pixels, so its count alone cannot prove that every image changed. Across 44 captures, every measured interval fell within the recorder’s tolerance of a whole number of panel refreshes and the recorder flagged no gaps. The 42 captures with an active audio-track counter recorded zero additional underrun frames. Both silent N64 runs lacked a counter. The bsnes and Mesen rows were added afterwards with the same method and are not part of those counts. [Per-run counts, settings and hashes](../data/display/preset-coverage-20261128.json) · [bsnes and Mesen runs](../data/display/bsnes-mesen-20261128.json)

**Stock and calibrated comparisons**

| System and core | Declared fps | Callbacks/s | Panel choice · pin Hz | Seconds | Holds >1 refresh | Source − presents |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| GBA · mGBA | 59.72750 | 59.7276 | Factory · 60.2719 | 128 | 70 | 0 |
| GBA · mGBA | 59.72750 | 59.7286 | GBA · 59.7269 | 125 | 0 | 0 |
| NES · Nestopia (NTSC) | 60.09881 | 60.1000 | Factory · 60.2719 | 125 | 22 | 0 |
| NES · Nestopia (NTSC) | 60.09881 | 60.0990 | NES · 60.0992 | 125 | 0 | 0 |
| NAOMI · Flycast (Crazy Taxi attract mode) | 59.79377 | 59.6253 | Factory · 60.2719 | 125 | 80 | +1 |
| NAOMI · Flycast (Crazy Taxi attract mode) | 59.79377 | 59.6217 | Beetle progressive · 59.8275 | 125 | 26 | +1 |

**Single-preset checks**

| System and core | Declared fps | Callbacks/s | Panel choice · pin Hz | Seconds | Holds >1 refresh | Source − presents |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| GB · Gambatte | 59.72750 | 59.7287 | GBA · 59.7269 | 124 | 0 | 0 |
| GBC · Gambatte | 59.72750 | 59.7280 | GBA · 59.7269 | 124 | 0 | +1 |
| SNES · Snes9x (NTSC) | 60.09881 | 60.0994 | NES · 60.0992 | 124 | 0 | 0 |
| SNES · bsnes (NTSC) | 60.09881 | 60.0942 | NES · 60.0992 | 126 | 0 | 0 |
| NES · Mesen (NTSC) | 60.10 (log) | 60.0953 | NES · 60.0992 | 126 | 0 | −1 |
| Game Gear · Gearsystem | 59.92274 | 59.9543 | NTSC · 59.9401 | 126 | 0 | +2 |
| Dreamcast · Flycast (VGA 480p) | 59.94530 | 59.9432 | NTSC · 59.9401 | 125 | 0 | +1 |
| Dreamcast · Flycast (composite 240p) | 59.82663 | 59.8244 | Beetle progressive · 59.8275 | 127 | 0 | -1 |
| Dreamcast · Flycast (composite 480i, state restored) | 59.82663 | 59.9413 | NTSC · 59.9401 | 128 | 0 | 0 |
| Sega CD · Genesis Plus GX | 59.92274 | 59.9237 | Genesis / Mega Drive · 59.9226 | 129 | 0 | +1 |
| 32X · PicoDrive | 60.00000 | 59.9996 | Modern · 59.9997 | 125 | 0 | 0 |
| PSP · PPSSPP | 59.94006 | 59.9401 | NTSC · 59.9401 | 125 | 0 | -1 |
| PC Engine CD · Beetle PCE Fast (diagnostic disc) | 59.82000 | 59.8258 | Beetle progressive · 59.8275 | 124 | 0 | -1 |
| Super Game Boy 2 · SameBoy | 59.72750 | 59.7250 | GBA · 59.7269 | 125 | 0 | -1 |

**Frontend pacing diagnostics**

| System and core | Declared fps | Callbacks/s | Panel choice · pin Hz | Seconds | Holds >1 refresh | Source − presents |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| N64 · Mupen64Plus-Next, silent grid uncapped | 60.00000 | 190.4810 | Modern · 59.9997 | 126 | 0 | +16,391 |
| N64 · Mupen64Plus-Next, silent grid with rate matching | 60.00000 | 59.9988 | Modern · 59.9997 | 125 | 0 | -1 |
| N64 · Mupen64Plus-Next, audio-paced grid | 60.00000 | 59.9815 | Modern · 59.9997 | 124 | 7 | +4 |
| N64 · Mupen64Plus-Next, audio grid with rate matching | 60.00000 | 59.9979 | Modern · 59.9997 | 126 | 0 | -1 |
| NAOMI · Flycast (Crazy Taxi), rate matching on | 59.79377 | 59.7717 | Beetle progressive · 59.8275 | 125 | 7 | 0 |

**Handy 60 setting with ~59.898 Hz programs**

| System and core | Declared fps | Callbacks/s | Panel choice · pin Hz | Seconds | Holds >1 refresh | Source − presents |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| Atari Lynx · Handy (60) | 60.00000 | 59.8968 | Modern · 59.9997 | 124 | 12 | -1 |
| Lynx · Handy (60), nearest earlier preset | 60.00000 | 59.8984 | Genesis / Mega Drive · 59.9226 | 305 | 7 | -1 |
| Lynx · Handy (60), rate matching on | 60.00000 | 60.0000 | Modern · 59.9997 | 126 | 0 | -1 |
| Lynx · Handy (60), first launch | 60.00000 | 59.8982 | 59.898 trial · 59.8983 | 305 | 0 | -1 |
| Lynx · Plasma 3.1, nearest earlier preset | 60.00000 | 59.8984 | Genesis / Mega Drive · 59.9226 | 308 | 7 | -1 |
| Lynx · Plasma 3.1, 59.898 trial | 60.00000 | 59.8993 | 59.898 trial · 59.8983 | 305 | 0 | +1 |

In 42Bastian’s *Plasma 3.1*, the sampled patch changed on 9,215 of 18,430 adjacent updates on the Genesis / Mega Drive preset. That part of the animation changed at about half the core’s ~59.898 callbacks/s. The table counts Android’s refreshes per layer presentation. [Plasma source](https://github.com/42Bastian/lynx_hacking/tree/3cda2827016cc2a96192ecb60d2f430a78fa7eab/248b/plasma3.1)

**Different-rate baselines**

| System and core | Declared fps | Callbacks/s | Panel choice · pin Hz | Seconds | Holds >1 refresh | Source − presents |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| PAL NES · Nestopia | 50.00698 | 50.0057 | Modern · 59.9997 | 65 | 647 | +2 |
| Super Game Boy (NTSC) · SameBoy | 61.16789 | 61.1655 | NES · 60.0992 | 89 | 0 | +95 |
| Atari Lynx · Handy (75) | 75.00000 | 74.9908 | Modern · 59.9997 | 65 | 0 | +978 |
| Virtual Boy · Beetle VB | 50.27000 | 50.2717 | Modern · 59.9997 | 65 | 629 | 0 |
| WonderSwan · Beetle Cygne | 75.47170 | 75.4748 | Modern · 59.9997 | 65 | 0 | +1,009 |

**Neo Geo baseline and timing trials**

| System and core | Declared fps | Callbacks/s | Panel choice · pin Hz | Seconds | Holds >1 refresh | Source − presents |
| --- | ---: | ---: | --- | ---: | ---: | ---: |
| Neo Geo AES · Geolith | 59.59948 | 59.5965 | GBA · 59.7269 | 128 | 16 | 0 |
| US AES · Geolith, first launch | 59.59948 | 59.5979 | AES trial · 59.5994 | 306 | 0 | 0 |
| US AES · Geolith, fresh launch | 59.59948 | 59.5987 | AES trial · 59.5995 | 305 | 0 | -2 |
| Neo Geo CDZ · Geolith, CD suite | 59.59948 | 59.5961 | GBA · 59.7269 | 125 | 16 | -1 |
| Neo Geo CDZ · Geolith, CD suite | 59.59948 | 59.5966 | AES trial · 59.5995 | 126 | 0 | -1 |
| Neo Geo MVS · Geolith | 59.18561 | 59.1818 | GBA · 59.7269 | 126 | 69 | +1 |
| US MVS · Geolith, first launch | 59.18561 | 59.1847 | MVS trial · 59.1827 | 605 | 36 | +37 |
| US MVS · Geolith, fresh launch | 59.18561 | 59.1834 | MVS trial · 59.1827 | 306 | 17 | +16 |
| US MVS · Geolith, rate matching on | 59.18561 | 59.7241 | GBA · 59.7269 | 126 | 0 | 0 |
| US MVS · Geolith, rate matching on | 59.18561 | 59.1190 | MVS trial · 59.1827 | 304 | 19 | 0 |

## Beetle Saturn NTSC test matrix

A macOS build of Beetle Saturn at commit `7126d65` returned **59.82650314089141 fps** from `retro_get_system_av_info` with the default NTSC region and no game loaded. This checks what the binary advertises. The Android capture shows why the declaration alone is insufficient. With frontend rate matching off on the factory panel, the scrolling grid produced 59.825 video callbacks/s in 240p and 59.940 in 480i. The two measurements cover 125.3 and 123.9 seconds respectively. In 480i each callback updated a field. The source branches on region and discusses the different ~59.7648 Hz MAME figure. [Core timing declaration](https://github.com/libretro/beetle-saturn-libretro/blob/7126d65b83b65b4316736434ecca2f5ff4f1a3dd/libretro.c#L1793-L1837)

For independent clocks, one refresh of drift takes about `1 / abs(panel Hz − source fps)` seconds at 1:1 cadence. The estimates assume full-speed emulation and no frontend rate matching. For ~59.92–59.922745 output on Master System or Genesis this gives 2.8–2.9 s on stock and about 50–58 s on NTSC. For Beetle Saturn the predicted drift is frequent enough to test the value of one additional preset directly.

| Android 60 Hz arm | Target or nominal Hz | Measured pin Hz on 11.0.8MR1, Nov 28 | Expected cadence at 59.826503 fps |
| --- | ---: | ---: | --- |
| Factory | 60 | 60.2722 | One extra refresh about every 2.24 s |
| Shipped NTSC | 59.94006 | 59.9402 | One extra refresh about every 8.8 s |
| Shipped GBA | 59.72750 | 59.7270 | Panel falls behind by one refresh about every 10.1 s |
| Beetle Saturn candidate | ~59.8265 | 59.8277 | Near 1:1 at the declared core rate. Actual drift depends on both clocks. |

**Capture each arm** in order, factory → NTSC → GBA → candidate. GBA is the closest shipped rate to the Beetle Saturn declaration and gives a useful comparison from below. The candidate was measured through the existing calibration service on the development NP05J running 11.0.8MR1. Its rate on 11.0.7 has yet to be characterized. Record model, exact firmware/module, frontend and core versions, game and region, save/scene, output mode and reported fps. Keep governor, thermal mode, starting temperature, graphics settings and renderer fixed. Record emulator speed, audio driver, VSync, swap interval, timing skew and measured refresh for every capture.

| Scene | Capture in each arm | What to compare |
| --- | --- | --- |
| NTSC 240p steady pan | Replay the same full-speed section for at least 2 min. Extend near-match comparisons to 5–10 min. | Distribution of refreshes per presentation, raw counts per minute of repeats and drops, speed and audio underruns. |
| NTSC 480i steady motion | Same durations. Log deinterlacer, whether the frontend presents fields or complete frames, and the baseline animation rate. | At roughly 30 complete frames/s over ~60 fields/s, a two-refresh hold can be correct. Score deviations from the observed baseline. |
| 240p ↔ 480i transition | Use a reproducible game or test scene that switches both ways. Timestamp each switch and the steady sections. | Record any core rate or frontend reinitialization, gaps, audio interruptions and recovery. Determine whether the core's output rate changes in 480i. |

For the 1:1 pan, log skipped source frames as well as extra refreshes. The GBA comparison approaches the source rate from below, so counting only repeated frames could make it look better than it is.

Repeat the matrix with frontend rate matching disabled and enabled, retaining the same sync settings within each comparison. Save raw per-layer SurfaceFlinger presentation times and histogram intervals in units of the **measured** refresh period. The recorder's clean-seconds score discounts expected panel repeats, so use the raw intervals. Pair these with timing-pin captures (two five-second windows) and verify Android stays at 60 Hz throughout. For dropped source frames, correlate with frontend counters or an identifiable frame sequence. A missing unique game frame cannot always be inferred from presentation timestamps. Record unavailable counters as unknown. [Capture method](development.md#how-a-run-is-measured), [panel timing method](display.md#the-panels-real-refresh-rates)

### What the Astra presented

One NP05J on 11.0.8MR1 ran the NTSC Saturn 240p Test Suite v0.3 beta 8
Grid Scroll Test at one pixel per update. RetroArch 1.22.2 used Beetle
Saturn, Vulkan, OpenSL ES, the same shader, Game Space Rise and the governor.
Each launch loaded the same state for its video mode. The output measured
330×224 for the progressive grid and 330×448 for the interlaced grid with
the core's overscan settings. The interlaced grid changed on each field.
[Saturn test disc](https://www.segasaturnshiro.com/wp-content/uploads/2025/11/240pTestSuite_Saturn_0_3_beta_8.zip)

| Panel timing | 240p, matching off | 480i, matching off |
| --- | --- | --- |
| Factory | 56 two-refresh holds in 125 s | 41 two-refresh holds in 124 s |
| NTSC | 15 two-refresh holds in 126 s | Every presentation lasted one refresh in 126 s |
| GBA | 12 more source callbacks than presentations in 128 s | 27 more source callbacks than presentations in 126 s |
| Beetle progressive | Every presentation lasted one refresh in 305 s, source and present counts within one | 34 more source callbacks than presentations in 306 s |

Repeating the progressive test from fresh launches gave 14 two-refresh holds
in 127 seconds on NTSC and zero in 126 seconds on Beetle progressive.

With matching off, audio sync paced the core, VSync and dynamic audio rate
control were off, and timing skew was zero. With matching on, VSync and
dynamic rate control were enabled, swap interval was one, skew was 0.05, and
the configured display rate came from the pin. On each of the four arms,
every presentation then lasted one refresh in both scenes. On the factory
panel that raised the progressive core rate from 59.825 to 60.269 fps.
Across all 16 captures the audio track recorded zero additional underrun
frames. The grid is silent, so these counters cannot establish sound quality.

A thin wrapper timestamped each core video callback and sampled a small
patch of the scrolling grid. Its eight positions repeated in sequence across
each steady capture. SurfaceFlinger supplied the actual presentation times
of the RetroArch layer. The counts above use the common interior of the two
traces and exclude startup history. A difference of one can come from a
frame already queued at an endpoint. Larger differences show missed source
updates in aggregate. The trace does not identify which individual image
the panel displayed. [Per-run counts and pin fits](../data/display/console-timing-20261128.json)

The same disc also switched from progressive to interlaced and back on all
four timings. Around each switch the longest interval between Android
presentations was 33.2 ms on factory timing and 16.7 ms on each calibrated
timing. The selected panel preset stayed fixed during the transition.
One RetroArch launch stopped responding before a GBA comparison. It was
restarted and the capture repeated from the same state.

### Other cores on the same preset

With frontend matching off, Beetle PSX's NTSC progressive test and Beetle
PCE Fast's scrolling HuCard each showed 15 extra-refresh holds on NTSC in
roughly two minutes. On Beetle progressive each had zero, with one layer
presentation for each source callback in the common window. The PSX core
used its auto-toggle FPS option and software renderer. Its 480i test
produced 59.940 field updates/s. On the progressive preset the core
produced 14 more updates than Android presented in 126 seconds. On NTSC
the counts agreed and every presentation lasted one refresh. These fixtures
exercise video cadence. Game-specific speed and sound still depend on the
title and settings. [Beetle PSX timing constants](https://github.com/libretro/beetle-psx-libretro/blob/b76bfc5f3ea1e4894aa4dda5682cb3326d977921/rhi/rhi_intf.h#L9),
[Beetle PCE Fast timing](https://github.com/libretro/beetle-pce-fast-libretro/blob/2e08e70fdb558ad865b738d48ffab5b03c4716e7/libretro.c#L41)

### Master System and Genesis on the existing NTSC preset

Both NTSC fixtures declared 59.922743 fps on desktop. On Android with
frontend matching off, the Genesis Plus GX grid ran at 59.923 updates/s and
the Gearsystem scroll test ran at 59.952. The sampled image patch changed
on every core callback in all four runs.

| Core and scene | Factory, 60.2722 Hz | NTSC, 59.9402 Hz |
| --- | --- | --- |
| Genesis Plus GX, 240p Test Suite v1.22 grid | 45 two-refresh holds in 127 s | 5 in 306 s, source and presentation counts within one |
| Gearsystem, Master System Scroll Test Program v1.00 | 39 two-refresh holds in 124 s | Zero in 310 s, with four more source callbacks than presentations |

NTSC brought both scrolling scenes much closer to one update per refresh.
The follow-up below tests whether a dedicated 59.923 Hz target removes the remaining Genesis holds.
Gearsystem's measured output gives little reason to share that target on
the strength of its declared rate alone. These runs cover NTSC Master
System and Genesis. The [representative core captures](#representative-core-captures) list separate tests for additional Sega systems.
[Master System fixture](https://www.smspower.org/Homebrew/ScrollTestProgram-SMS),
[Genesis fixture](https://buildbot.libretro.com/assets/cores/Sega%20-%20Mega%20Drive%20-%20Genesis/240pTestSuite-MD_Genesis-latest.zip)

### Genesis and melonDS DS follow-up

On the same NP05J and firmware, Genesis Plus GX replayed the 320×224 grid.
For DS, both core releases direct-booted the same DS homebrew and rendered
a 256×384 scrolling grid in software. RetroArch 1.22.2 used Vulkan, Game
Space Rise, audio sync and swap interval 1, with VSync and dynamic audio
rate control off and maximum timing skew zero. Every adjacent pair of
sampled grid images changed. A source-minus-present count of ±1 can come
from a frame in the queue at a measurement endpoint.

| Core and panel selection | Measured panel Hz | Core updates/s | Seconds | Extra-refresh holds | Source callbacks minus presentations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Genesis Plus GX, NTSC | 59.9400 | 59.9228 | 305.7 | 5 | -1 |
| Genesis Plus GX, 59.923 trial | 59.9227 | 59.9228 | 308.9 | 0 | +1 |
| Genesis Plus GX, 59.923 trial, fresh launch | 59.9227 | 59.9223 | 304.8 | 0 | -1 |
| melonDS DS v1.4.0, NTSC | 59.9398 | 59.8234 | 144.6 | 17 | -1 |
| melonDS DS v1.4.0, 59.898 trial | 59.8982 | 59.8235 | 149.7 | 11 | -1 |
| melonDS DS v1.4.0, Beetle progressive | 59.8277 | 59.8253 | 305.2 | 0 | 0 |
| melonDS DS v1.1.8, NTSC | 59.9400 | 59.8978 | 304.8 | 12 | 0 |
| melonDS DS v1.1.8, 59.898 trial | 59.8983 | 59.8976 | 304.8 | 0 | 0 |

**Genesis Plus GX.** These paired measurements are the basis for the
development build’s Genesis / Mega Drive preset. The existing NTSC button
remains a close fit on earlier builds. The test covers this core and scene. Gearsystem delivered a
different rate on Master System in the earlier comparison.

**Nintendo DS.** Use the existing Beetle progressive button for the tested
v1.4.0 core. Choose Lynx / legacy DS for v1.1.8, whose audio clock and declared frame rate differ. The later Handy comparisons found a second use for the tested 59.898 Hz timing. [Per-run data, test
binary hashes and physical timing measurements](../data/display/genesis-ds-20261128.json)

### Rollback and release decision

| Beetle progressive on 11.0.8MR1 | Device result |
| --- | --- |
| App selection and restart | Selected the new row on screen. The saved ID and checked row survived app restart. The new app also recovered a stored selection on a service that lacked the capability. |
| Normal reboot with calibration enabled | 67.85 s from reboot request to active, then 59.82775 Hz at the pin. |
| Normal reboot with calibration disabled | The saved off choice survived and the timing pin measured 60.2724 Hz. |
| Four normal wakes | The timing pin measured 59.8275–59.8276 Hz after each wake. |
| Switch 60 → 120 → 60 → 165 → 60 | 119.99969 and 164.99896 Hz in the high modes. Both returns to 60 Hz measured 59.8275–59.8276 Hz. Additional switches gave 89.99965 and 143.99673 Hz at 90 and 144. |
| Screen off during calibration | The helper stopped during its check and waited for a full wake. Recovered at 59.82747 Hz, with all ten journal entries complete, the in-flight guard cleared and no display-link error found in the kernel log for the interruption. |
| Switch calibration off | The service verified the owned words, cleared its journal and returned the panel to 60.2721 Hz. |
| Disable or mark the module for removal | In separate trials each marker stopped both daemons and cleared the ten-word journal. The pin returned to 60.2723 Hz on disable and 60.2717 Hz on removal. The removal marker was cleared before reboot to preserve the owner’s installation. |
| Injected watchdog boot reason | With the preset enabled, the service held factory timing at 60.2721 Hz and kept the hold across its own restart. Switching off and back on restored the saved progressive timing. The test injected the reason without inducing a crash. |

The development Genesis / Mega Drive row was also selected in the app on 11.0.8MR1. The service saved its ID, reapplied it after a reboot and a wake, and measured 59.9223–59.9229 Hz across those three checks. Switching calibration off restored 60.2721–60.2724 Hz and cleared the journal. [Selection and rollback measurements](../data/display/preset-coverage-20261128.json)

The installed **0.5.0-dev.4** app exposed all nine manual choices. Neo Geo AES, Neo Geo MVS and Lynx / legacy DS each retained their checked row after app restart and reapplied after a normal reboot and wake.

| Saved choice | Reboot request to active | Pin after reboot | Pin after wake |
| --- | ---: | ---: | ---: |
| Neo Geo AES | 67.3 s | 59.59936–59.59960 Hz | 59.59913–59.59946 Hz |
| Neo Geo MVS | 67.1 s | 59.18263–59.18279 Hz | 59.18236–59.18281 Hz |
| Lynx / legacy DS | 67.2 s | 59.89817–59.89861 Hz | 59.89832–59.89853 Hz |

With Lynx / legacy DS selected, Android switched to 120 and 165 Hz and returned to ~59.898 Hz after each. Disabling calibration with an older service that lacked the saved AES choice recovered the factory choice. Disabling it during a transient status timeout preserved the saved Lynx / legacy DS choice for the next enable. Marking the module for removal stopped the service and restored 60.2723–60.2730 Hz at the pin. The marker was cleared before reboot to keep the app, data and module installed. [Installed build checks and pin windows](../data/display/preset-coverage-20261128.json)

On the installed build, the final sweep measured all nine manual presets at the timing pin and all five Android modes. The 60, 90, 120, 144 and 165 Hz modes averaged 59.99992, 89.99979, 119.99968, 143.99674 and 164.99852 Hz. The 144 and 165 Hz fits account for edges the observer missed. The final check restored the original RetroArch configuration and left calibration on Modern with the governor enabled. [Final pin windows and retained settings](../data/display/preset-coverage-20261128.json)

The app shows each development preset when the panel service reports support for it. The service and helper
apply each measured pair through the same screen-power checks, rollback
journal and watchdog hold. The five additional presets still need qualification on 11.0.7. At 165 Hz the observer missed five rising and five
falling edges in each five-second window. The fit accounts for the missing
refresh slots. Every edge was captured in the other mode-switch windows.
The public 0.4.2 release contains the original four
choices. [Calibration path and safeguards](display.md#how-calibration-works)
