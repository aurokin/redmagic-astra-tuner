# RedMagic Astra Tuner

Smooth frame rates on the RedMagic Astra without Diablo mode, and a screen
that refreshes at the rate it claims to.

One Magisk module with two parts and an app to switch them:

- **The governor.** The Astra's own frame governor saves power by letting
  games run right on the edge of their deadline, so emulators in Balance or
  Rise stutter and drop frames, and Diablo fixes it only by pinning every clock
  at the top. The governor watches every frame a game shows and gives it the
  lowest CPU and GPU clocks that keep it on time: Diablo's smoothness at a
  fraction of its power and heat.
- **Display calibration** (experimental, off until you switch it on). The
  panel's "60 Hz" measured 60.2722 Hz. Fixed-rate content that isn't already
  synchronized to the panel can hitch during a steady pan. Calibration corrects
  all five modes and lets you match the 60 Hz mode to your source.

![The app in landscape: the Display pane with the measured refresh rate, calibration switch and presets beside the Governor pane.](docs/app-landscape.png)

| Super Mario Galaxy, heaviest scene | Smooth seconds | Speed | Power |
| --- | --- | --- | --- |
| Balance, stock | 0% | 71% | 3.7 W |
| Diablo | 100% | 100% | 7.5 W |
| Balance, with the governor | 100% | 100% | 4.5 W |

| Refresh mode | Stock panel | Calibrated |
| --- | ---: | ---: |
| 60 Hz | 60.272 Hz | 60.000, 59.940, 59.727 or 60.099 Hz. On 11.0.8MR1 also 59.827, 59.923, 59.599, 59.183 or 59.898 Hz. |
| 90 Hz | 90.408 Hz | 90.000 Hz |
| 120 Hz | 120.544 Hz | 120.000 Hz |
| 144 Hz | 144.653 Hz | 143.997 Hz |
| 165 Hz | 166.056 Hz | 164.999 Hz |

## Is it for you?

You need:

- a **RedMagic Astra (NP05J)** on the global **RedMagicOS 11.0.7** or
  **11.0.8MR1**; it was built and measured on one tablet, on those two builds;
- an **unlocked bootloader and root with Magisk** (20.4 or later).

The module refuses to install on any other device. On another RedMagicOS
build the governor runs, unmeasured, and display calibration stays at factory
timing: its values were measured at the panel on those two builds only.

**European 11.0.8 (`REDMAGICOS11.0.8_NP05J_EU`) is in testing**, from 0.5.1-eu.1.
Nothing has been measured on it yet. Calibration offers Modern, NTSC, GBA and
NES there, and leaves the panel alone if the display driver, the controller or
its factory timing differs from the tested tablet's.

Root can affect app compatibility. Stock users can try
[RetroArch rate matching](#retroarch-on-a-stock-astra) without installing the module.

**RedMagic 10 Pro and Astra 2 are unvalidated.** A governor port may be
feasible. Display calibration depends on the panel, driver and firmware build.
A contributor with a 10 Pro can start by sharing the exact model and firmware,
stock timing measurements, and a repeatable game scene with baseline frame
times and performance mode. Keep the NP05J install gate and Astra timing words
specific to the Astra while evaluating a port.

## Install

1. Download `redmagic-astra-tuner-<version>.zip` from the repository's
   [Releases](https://github.com/aurokin/redmagic-astra-tuner/releases) page (or build
   it with `sh module/build-zip.sh`).
2. In the Magisk app: **Modules → Install from storage**, pick the zip. It
   installs the module and its app, both named **RedMagic Astra Tuner**.
3. Reboot. The governor starts about 15 seconds after the tablet has booted.

To update, install the new zip the same way. To remove everything, remove
**RedMagic Astra Tuner** in Magisk's Modules list and reboot: the governor, calibration and
the app all go, and the panel is back at factory timing. To pause both parts,
switch the module off there: within a few seconds the governor hands the
clocks back and the panel returns to factory timing. Switch it back on and
reboot to resume.

## Using the governor

The governor is on after installing. **Enable governor** controls both Game
Space tuning and the screen-on CPU minimum outside games. The app remembers
the switch across reboots. Display calibration has its own switch.

- **Games must be in Game Space.** The governor only takes over in apps that
  Game Space treats as games, outside Diablo. Add an emulator or game to Game
  Space if it isn't there.
- **Pick Balance or Rise per game, not Diablo.** Balance is enough for most
  emulators, streaming and lighter games. Try Rise for the heaviest games (PS2,
  demanding GameCube and Wii scenes): it keeps more headroom and the vendor's
  heat limits start later. God of War II and F-Zero GX gained from it;
  Shadow of the Colossus is as good in either since 0.4.1. In Diablo the
  governor stands aside, and some 30 fps games pace worse there than in
  either governed mode.
- **Refresh rate per game.** Game Space starts each game at 60 Hz unless you
  change it with the refresh button in the in-game overlay. The governor holds
  120, 144 and 165 Hz games at full rate too.
- **Streaming** (Moonlight, Artemis): add the app to Game Space and use
  Balance. The governor recognises a stream and keeps the clocks low.
- **Outside games** it only keeps the performance cores from idling so low
  that video drops frames. No setup needed.

## Using display calibration

Open the app's **Display** pane. The large number is the panel's real refresh rate,
measured as you look at it. Switch on **Calibrate refresh rates** and choose
the preset for the rate your game, core or video actually outputs.
**You choose manually.** Your selection carries over to the next game, core
or video mode until you change it. The choice applies when Android selects
60 Hz. Use the per-game refresh button in the Game Space overlay if needed.

<img src="docs/app-portrait.png" width="420" alt="The app in portrait, showing all nine 60 Hz presets above the Governor switch.">

| Choice | Rate | When to try it |
| --- | ---: | --- |
| Modern | 60.000 Hz | Games, streams and video with verified 60.000 output, including NTSC 32X in PicoDrive and full-speed 60 fps N64 output. |
| NTSC | 59.940 Hz | 60000/1001 video, tested Flycast VGA 480p or composite 480i, Beetle Saturn/PSX 480i, and GameCube/Wii, PS2 or PSP setups near 59.94. A close fit for NTSC Master System and Game Gear in Gearsystem. |
| GBA | 59.727 Hz | GBA in mGBA, GB/GBC in Gambatte and Super Game Boy 2 in SameBoy when output is ~59.7275. |
| NES | 60.099 Hz | NTSC NES and SNES near 60.099. Tested in Nestopia, Mesen, Snes9x and bsnes. |
| Beetle progressive (11.0.8MR1 only) | 59.827 Hz | Beetle Saturn and Beetle PSX in NTSC progressive mode, plus Flycast composite 240p, Beetle PCE Fast and melonDS DS v1.4.0. Use NTSC for tested 480i output near 59.940. |
| Genesis / Mega Drive (11.0.8MR1 only) | 59.923 Hz | Tested NTSC Genesis and Sega CD output in Genesis Plus GX. Use NTSC for the tested Master System setup. |
| Neo Geo AES (11.0.8MR1 only) | 59.599 Hz | Geolith running the AES home system or tested US CDZ disc output. Choose MVS for the arcade system. |
| Neo Geo MVS (11.0.8MR1 only) | 59.183 Hz | Approximate match for Geolith’s MVS arcade output. It keeps arcade speed closer to native. GBA with frontend rate matching gave smoother spacing at about 0.91% faster. |
| Lynx / legacy DS (11.0.8MR1 only) | 59.898 Hz | Handy set to 60 when the program delivers ~59.898, including the tested *Plasma 3.1*. Also melonDS DS v1.1.8. For v1.4.0 use Beetle progressive. |

Release 0.5.0 adds the last five choices on NP05J firmware 11.0.8MR1; 0.4.2
had the first four. On 11.0.7, or
with an earlier panel service, the app offers the choices the service supports.

The timing guide identifies the core, version, region and video mode for each test. It also lists systems that need a different panel rate or more device captures. [Console timing guide](docs/console-timing.md)

**Leave calibration enabled to reapply your choice automatically.** On two
normal boots it took about 67 seconds from the reboot request to **Calibrated**.
It also reapplies after a normal wake. You may see a brief flicker.

**If the app says the tablet restarted by itself**, calibration has paused at
factory timing after a watchdog or kernel-panic restart. Switch **Calibrate
refresh rates** off and back on when you want to resume. The guard was tested
by setting the boot reason without provoking a panic.

**At 165 Hz** the panel gets its own correction, from 166.0558 to about
164.999 Hz. Neither rate gives ~60 fps content a whole number of refreshes
per frame. The 165 Hz SuperTuxKart results measure the governor keeping a
high-rate game on time. For ~60 fps emulation, select 60 Hz and match the core.
The 90, 120 and 144 Hz corrections also apply with any choice.

- **To go back**, switch it off with the screen on and wait for **Factory
  timing**. A reboot with it off also does it; nothing is stored in the panel.
- **Why it is experimental.** It has been measured on one tablet.
  During development that tablet restarted while waking twice. The cause was
  found (a calibration packet reaching the panel as it powered down) and
  fixed in 0.4: some 2,170 calibration runs cut short on purpose by switching
  the screen off, 88 of them with a packet inside a millisecond of the
  panel's power-down, gave no restart, where the 18th had before. What that
  cannot show is other tablets, or months of ordinary use. If the tablet
  restarts by itself, please report it.
  [docs/display.md](docs/display.md#restarts-on-waking-found-and-fixed) has
  the whole story.

### RetroArch on a stock Astra

1. Select 60 Hz for RetroArch and check the active mode in Game Space. In
   **Settings → Video → Output**, let **Estimated Screen Refresh Rate**
   settle and use that estimate for **Vertical Refresh Rate**.
2. In **Video → Synchronization**, enable VSync and set **VSync Swap Interval**
   to **1**. Leave **Sync to Exact Content Framerate** off for this fixed
   display setup. That option targets variable-refresh displays.
3. In **Audio → Synchronization**, enable audio sync. The measured setup also
   used dynamic audio rate control. **Maximum Timing Skew**
   controls how far RetroArch may adjust the core's speed. For example, a
   fractional limit of 0.01 (1%) allows the ~0.554% difference between
   59.940 and 60.2722. Check a steady pan and listen for audio breakup.

If the chain locks one-to-one, the core in that example runs about 0.554%
faster and audio pitch may change. The panel keeps its factory timing.
On the test Astra at factory timing, Beetle Saturn's progressive scrolling
test ran at 59.825 fps with matching off and showed 56 extra-refresh holds in
125 seconds. With matching on it ran at 60.269 fps and showed none in 126
seconds. The governor and render settings were held fixed. Android treats an
app's frame-rate request as a preference among available modes. [Libretro VSync guide](https://docs.libretro.com/guides/optimal-vsync/#maximum-timing-skew-speed-and-pitch-against-smoothness)
· [Android frame-rate API](https://developer.android.com/media/optimize/performance/frame-rate)

## What to expect

Measured on the tablet against the stock behaviour in the same mode
(details in [docs/results.md](docs/results.md)):

| | Stock | With the module |
| --- | --- | --- |
| Emulator scenes at 60 Hz, Balance | 7 of 16 scenes below 90% smooth seconds | 15 of 16 at 88% or better |
| SuperTuxKart at 165 Hz, 30 minutes | 1.35 late frames a second | 99.9% smooth seconds |
| Games at 120 and 144 Hz | occasional late frames | every second smooth |
| Game streaming | the same frames | the same frames, decoded up to 1.6 ms faster, same power |
| 60 fps video outside games | 58.8 fps | 59.8 fps, no measurable power cost |
| 60 fps video in VLC, 30 seconds, calibrated to Modern | 32-57 long frames | none in 8 of 12 captures |

Against Diablo, the same smoothness in nearly every game at half to two thirds
of the power.

## Good to know

- **The first two or three minutes after starting a game** use 1.5-2 W more
  than later, while the governor works down from ample clocks.
- **In Rise it stays under the vendor's heat cut** where it can: God of War II
  ran 28 minutes without the cut, three times out of three, at 1.4 W less than
  without this heat control (which reached the cut after 18-26 minutes).
- **A game too heavy for the GPU at your refresh rate** (an Android game at
  maximum settings at 165 Hz) still hits the tablet's heat limit; the governor
  cannot make the tablet cooler. Cap the game's frame rate or lower its
  settings.
- **Super Mario Galaxy at full emulator speed** showed 22 repeated frames in
  67 seconds on the factory 60 Hz mode and 2–4 in roughly two minutes on
  NTSC across three governed runs. See the [frame-duration histogram](docs/display.md#what-that-means-for-content).
- **The system's Auto refresh setting can pull a 165 Hz game down to 120 Hz**
  on 11.0.7, when the Refresh Rate quick-settings tile refreshes. That is the
  vendor's software; see
  [docs/display.md](docs/display.md#the-vendors-refresh-setting).
- **Faster fan speeds don't help**: running the fan at full speed changed no
  temperature in three tests, so the governor leaves the fan to the system.

## Safety

**The governor** only sets clock limits that the kernel already exposes, and
only at runtime: a reboot clears every value. It never raises a clock above
the vendor's own limits, never touches thermal protection, the bootloader or
the firmware, and hands every setting back when a game ends, when you switch
to Diablo, or if it stops.

**Display calibration** writes ten timing values to the panel's controller
over the display link, the same link the tablet's own driver uses. They live
in the controller's working memory: the panel forgets them whenever it powers
down, and nothing is ever written to its flash. It only runs on the two
firmware builds it was measured on and the European build in testing, checks the controller's identity first,
and stops until the next sleep and wake if anything reads back wrong. Its
packets go through the display driver's own command path, which the driver
locks against the panel powering down. It is the newer and less proven half;
see why it is experimental above.

Removing the module returns the tablet to stock behaviour after a reboot.

## More

[docs/](docs/README.md) explains how both parts work, how the RedMagic system
decides clocks and heat limits, the display, every measurement, and how to
develop and test changes.

## License

[MIT](LICENSE): use it, change it and ship it, in open or closed software,
as long as the copyright notice stays with it. That covers the code, the
documentation and the measurements. Bringing this to other devices is
welcome, and so is RedMagic taking whatever helps the stock software.

The one file that is not ours is
`module/zip/META-INF/com/google/android/update-binary`, the standard installer
stub every Magisk module carries, from the [Magisk](https://github.com/topjohnwu/Magisk)
project.
