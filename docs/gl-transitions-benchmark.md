# Speed of all GL Transitions on the Galaxy Tab 4 8.0 LTE

All 501 effects of [GL Transitions](https://gl-transitions.com) (version `938f483`),
measured on 2026-12-23 on the tablet's graphics chip (Adreno 305) and sorted by speed.

| Pictures per second | Effects |
|---|---:|
| 60 or more | 99 |
| 40 to 60 | 39 |
| 25 to 40 | 50 |
| 10 to 25 | 70 |
| 2.5 to 10 | 117 |
| less than 2.5 | 124 |
| could not be measured | 2 |

- **FPS** is the average over the whole effect, **Slowest** its slowest moment. **Preparing**
  is the time the chip needs once before the effect can start.
- **★** marks the 12 effects chosen for the slideshow.
- **On the screen it is slower.** These numbers are for drawing in memory at the full
  1280x800. Showing a picture takes roughly another 10 to 20 ms: `PerlinDissolve` reaches
  60 here and 33 in the slideshow, `PhotoDevelop` 46 and 25. `PaperTear`, with 32 here,
  still reaches 28 there. So effects with 30 or more here run smoothly at full size.
- **Slow effects can be drawn smaller** and enlarged, which is several times faster but
  softer. The slideshow does that with six of the 12.
- **\*** means the measurement stopped early, because one picture took longer than 0.4
  seconds. The number then only covers the part before that.
- Method: 11 moments of each effect, each drawn three times, the middle value counts.
  Repeating 24 effects gave the same speed within 3%. The slideshow was off.
  Script: [measure-effects.py](../tools/gpu-test/measure-effects.py).

| # | Effect | FPS | Slowest | Preparing | Author |
|---:|---|---:|---:|---:|---|
| 1 | [CircleIris](https://gl-transitions.com/editor/CircleIris) | 154.1 | 135.5 | 0.02 s | Fernando Kuteken |
| 2 | [SplitSlideInOutVertical](https://gl-transitions.com/editor/SplitSlideInOutVertical) | 138.2 | 137.3 | 0.07 s | OllyOllyOlly |
| 3 | [SplitSlideOutHorizontal](https://gl-transitions.com/editor/SplitSlideOutHorizontal) | 138.2 | 136.3 | 0.04 s | OllyOllyOlly |
| 4 | [SplitSlideOutVertical](https://gl-transitions.com/editor/SplitSlideOutVertical) | 137.3 | 136.1 | 0.04 s | OllyOllyOlly |
| 5 | [RectangleIris](https://gl-transitions.com/editor/RectangleIris) | 127.7 | 127.0 | 0.06 s | martiniti |
| 6 | [SplitSlideInOutHorizontal](https://gl-transitions.com/editor/SplitSlideInOutHorizontal) | 127.2 | 125.9 | 0.09 s | OllyOllyOlly |
| 7 | [SplitSlideInVertical](https://gl-transitions.com/editor/SplitSlideInVertical) | 121.7 | 120.4 | 0.04 s | OllyOllyOlly |
| 8 | [Fold](https://gl-transitions.com/editor/Fold) | 114.8 | 100.8 | 0.02 s | nwoeanhinnogaehr |
| 9 | [SplitSlideInHorizontal](https://gl-transitions.com/editor/SplitSlideInHorizontal) | 113.3 | 112.2 | 0.10 s | OllyOllyOlly |
| 10 | [LeftRight](https://gl-transitions.com/editor/LeftRight) | 113.0 | 100.5 | 0.06 s | zhmy |
| 11 | [TopBottom](https://gl-transitions.com/editor/TopBottom) | 112.2 | 100.7 | 0.11 s | zhmy |
| 12 | [SlideAwayRight](https://gl-transitions.com/editor/SlideAwayRight) | 111.9 | 98.2 | 0.05 s | lizhongjian |
| 13 | [RectangleCover](https://gl-transitions.com/editor/RectangleCover) | 111.2 | 110.6 | 0.05 s | martiniti |
| 14 | [PolkaDotsCurtain](https://gl-transitions.com/editor/PolkaDotsCurtain) | 109.1 | 103.3 | 0.05 s | bobylito |
| 15 | [Comb](https://gl-transitions.com/editor/Comb) | 108.9 | 106.8 | 0.02 s | gre |
| 16 | [ZoomInOut](https://gl-transitions.com/editor/ZoomInOut) | 108.4 | 98.1 | 0.05 s | OllyOllyOlly |
| 17 | [Slides](https://gl-transitions.com/editor/Slides) | 108.3 | 102.2 | 0.05 s | Mark Craig |
| 18 | [Pixelize](https://gl-transitions.com/editor/Pixelize) | 107.2 | 91.5 | 0.05 s | gre |
| 19 | [CrossWarp](https://gl-transitions.com/editor/CrossWarp) | 105.5 | 104.2 | 0.02 s | Eke Péter <peterekepeter@gmail.com> |
| 20 | [TvStatic](https://gl-transitions.com/editor/TvStatic) | 103.5 | 98.4 | 0.05 s | Brandon Anzaldi |
| 21 | [BowTie](https://gl-transitions.com/editor/BowTie) | 101.8 | 100.8 | 0.03 s | KMojek |
| 22 | [NoiseDissolve](https://gl-transitions.com/editor/NoiseDissolve) | 99.9 | 99.2 | 0.05 s | towrabbit |
| 23 | [SimpleZoomOut](https://gl-transitions.com/editor/SimpleZoomOut) | 99.3 | 98.0 | 0.05 s | Tianshuo |
| 24 | [Rolls](https://gl-transitions.com/editor/Rolls) | 99.3 | 94.3 | 0.06 s | Mark Craig |
| 25 | [Fade](https://gl-transitions.com/editor/Fade) | 99.2 | 98.7 | 0.02 s | gre |
| 26 | [VerticalClose](https://gl-transitions.com/editor/VerticalClose) | 99.1 | 98.5 | 0.05 s | martiniti |
| 27 | [DiamondWipe](https://gl-transitions.com/editor/DiamondWipe) | 98.7 | 97.7 | 0.02 s | gre |
| 28 | [MultiplyBlend](https://gl-transitions.com/editor/MultiplyBlend) | 98.5 | 97.2 | 0.05 s | Fernando Kuteken |
| 29 | [WindowBlinds](https://gl-transitions.com/editor/WindowBlinds) | 98.4 | 97.2 | 0.04 s | Fabien Benetou |
| 30 | [Chessboard](https://gl-transitions.com/editor/Chessboard) | 98.3 | 97.5 | 0.02 s | lql |
| 31 | [VerticalOpen](https://gl-transitions.com/editor/VerticalOpen) | 98.3 | 97.5 | 0.04 s | martiniti |
| 32 | [ZoomWipeLeft](https://gl-transitions.com/editor/ZoomWipeLeft) | 98.1 | 95.3 | 0.06 s | Handk |
| 33 | [DirectionalWipe](https://gl-transitions.com/editor/DirectionalWipe) | 98.1 | 93.2 | 0.02 s | gre |
| 34 | [Wind](https://gl-transitions.com/editor/Wind) | 98.0 | 97.0 | 0.05 s | gre |
| 35 | [WindowSlices](https://gl-transitions.com/editor/WindowSlices) | 97.6 | 94.2 | 0.04 s | gre |
| 36 | [HorizontalOpen](https://gl-transitions.com/editor/HorizontalOpen) | 97.4 | 96.6 | 0.05 s | martiniti |
| 37 | [SquaresWipe](https://gl-transitions.com/editor/SquaresWipe) | 97.3 | 96.5 | 0.06 s | gre |
| 38 | [SimpleZoom](https://gl-transitions.com/editor/SimpleZoom) | 97.0 | 94.9 | 0.06 s | 0gust1 |
| 39 | [FlashFade](https://gl-transitions.com/editor/FlashFade) | 96.9 | 96.2 | 0.02 s | gre |
| 40 | [CircleOpen](https://gl-transitions.com/editor/CircleOpen) | 96.8 | 92.7 | 0.02 s | gre |
| 41 | [RandomSquares](https://gl-transitions.com/editor/RandomSquares) | 96.6 | 91.9 | 0.05 s | gre |
| 42 | [Overexposure](https://gl-transitions.com/editor/Overexposure) | 96.3 | 95.2 | 0.04 s | Ben Zhang |
| 43 | [PlusWipe](https://gl-transitions.com/editor/PlusWipe) | 95.5 | 95.2 | 0.06 s | gre |
| 44 | [FadeColor](https://gl-transitions.com/editor/FadeColor) | 94.4 | 90.7 | 0.02 s | gre |
| 45 | [Directional](https://gl-transitions.com/editor/Directional) | 94.4 | 89.1 | 0.02 s | Gaëtan Renaudeau |
| 46 | [ClockWipe](https://gl-transitions.com/editor/ClockWipe) | 93.7 | 91.6 | 0.02 s | Fernando Kuteken |
| 47 | [ZoomWipeRight](https://gl-transitions.com/editor/ZoomWipeRight) | 93.7 | 90.8 | 0.06 s | Handk |
| 48 | [ColorWrap](https://gl-transitions.com/editor/ColorWrap) | 93.4 | 90.5 | 0.02 s | Yoni Maltsman @friendlyspinach |
| 49 | [WedgeWipe](https://gl-transitions.com/editor/WedgeWipe) | 93.1 | 92.5 | 0.07 s | gre |
| 50 | [DirectionalEased](https://gl-transitions.com/editor/DirectionalEased) | 92.8 | 90.2 | 0.03 s | Max Plotnikov |
| 51 | [StaticWipe](https://gl-transitions.com/editor/StaticWipe) | 92.5 | 92.2 | 0.06 s | Ben Lucas |
| 52 | [Squeeze](https://gl-transitions.com/editor/Squeeze) | 92.4 | 78.9 | 0.05 s | gre |
| 53 | [ColorPhase](https://gl-transitions.com/editor/ColorPhase) | 92.3 | 90.3 | 0.02 s | gre |
| 54 | [RadialWipe](https://gl-transitions.com/editor/RadialWipe) | 91.9 | 91.5 | 0.06 s | Xaychru |
| 55 | [SnakeBlockWipe](https://gl-transitions.com/editor/SnakeBlockWipe) | 91.9 | 90.3 | 0.06 s | gre |
| 56 | [DitherDissolve](https://gl-transitions.com/editor/DitherDissolve) | 91.8 | 88.5 | 0.07 s | gre |
| 57 | [FadeGrayscale](https://gl-transitions.com/editor/FadeGrayscale) | 91.7 | 87.1 | 0.02 s | gre |
| 58 | [Crosshatch](https://gl-transitions.com/editor/Crosshatch) | 91.3 | 90.9 | 0.02 s | pthrasher |
| 59 | [HorizontalClose](https://gl-transitions.com/editor/HorizontalClose) | 90.1 | 63.6 | 0.10 s | martiniti |
| 60 | [BowTieHorizontal](https://gl-transitions.com/editor/BowTieHorizontal) | 88.6 | 80.3 | 0.02 s | huynx |
| 61 | [InsetWipe](https://gl-transitions.com/editor/InsetWipe) | 88.2 | 87.6 | 0.12 s | gre |
| 62 | [GlowDissolve](https://gl-transitions.com/editor/GlowDissolve) | 88.0 | 85.5 | 0.02 s | hjm1fb |
| 63 | [Hexagonalize](https://gl-transitions.com/editor/Hexagonalize) | 88.0 | 79.2 | 0.09 s | Fernando Kuteken |
| 64 | [Dreamy](https://gl-transitions.com/editor/Dreamy) | 87.5 | 86.0 | 0.07 s | mikolalysenko |
| 65 | [ColorDistance](https://gl-transitions.com/editor/ColorDistance) | 86.9 | 86.4 | 0.03 s | P-Seebauer |
| 66 | [TilesWave](https://gl-transitions.com/editor/TilesWave) | 86.4 | 86.2 | 0.14 s | numb3r23 |
| 67 | [Pinwheel](https://gl-transitions.com/editor/Pinwheel) | 85.7 | 84.5 | 0.13 s | Mr Speaker |
| 68 | [LineFeed](https://gl-transitions.com/editor/LineFeed) | 85.0 | 77.5 | 0.14 s | gre |
| 69 | [SimpleFlip](https://gl-transitions.com/editor/SimpleFlip) | 84.5 | 63.5 | 0.04 s | nwoeanhinnogaehr |
| 70 | [RotateScaleVanish](https://gl-transitions.com/editor/RotateScaleVanish) | 83.8 | 77.9 | 0.06 s | Mark Craig |
| 71 | [ArrowWipe](https://gl-transitions.com/editor/ArrowWipe) | 82.9 | 82.3 | 0.08 s | gre |
| 72 | [BandWipe](https://gl-transitions.com/editor/BandWipe) | 82.3 | 79.2 | 0.03 s | gre |
| 73 | [Fisheye](https://gl-transitions.com/editor/Fisheye) | 81.4 | 79.2 | 0.02 s | gre |
| 74 | [SpiralBlockWipe](https://gl-transitions.com/editor/SpiralBlockWipe) | 80.8 | 78.7 | 0.15 s | gre |
| 75 | [DirectionalWarp](https://gl-transitions.com/editor/DirectionalWarp) | 80.7 | 68.6 | 0.02 s | pschroen |
| 76 | [DirectionalScaled](https://gl-transitions.com/editor/DirectionalScaled) | 80.5 | 75.8 | 0.02 s | Thibaut Foussard |
| 77 | [Curtains](https://gl-transitions.com/editor/Curtains) | 80.4 | 53.6 | 0.02 s | gre |
| 78 | [Bounce](https://gl-transitions.com/editor/Bounce) | 78.9 | 78.2 | 0.03 s | Adrian Purser |
| 79 | [RotateScaleFade](https://gl-transitions.com/editor/RotateScaleFade) | 78.8 | 74.7 | 0.06 s | Fernando Kuteken |
| 80 | [ZoomInCircles](https://gl-transitions.com/editor/ZoomInCircles) | 78.2 | 73.4 | 0.14 s | dycm8009 |
| 81 | [FallOver](https://gl-transitions.com/editor/FallOver) | 77.7 | 75.0 | 0.02 s | gre |
| 82 | [SawtoothWipe](https://gl-transitions.com/editor/SawtoothWipe) | 76.8 | 75.6 | 0.14 s | gre |
| 83 | [Ripple](https://gl-transitions.com/editor/Ripple) | 74.5 | 70.8 | 0.11 s | gre |
| 84 | [FlowerWipe](https://gl-transitions.com/editor/FlowerWipe) | 74.4 | 74.1 | 0.08 s | Fernando Kuteken |
| 85 | [StaticFade](https://gl-transitions.com/editor/StaticFade) | 72.8 | 72.4 | 0.08 s | Ben Lucas |
| 86 | [Swap](https://gl-transitions.com/editor/Swap) | 69.3 | 63.1 | 0.18 s | gre |
| 87 | [DreamyZoom](https://gl-transitions.com/editor/DreamyZoom) | 68.6 | 67.8 | 0.03 s | Zeh Fernando |
| 88 | [DoomMelt](https://gl-transitions.com/editor/DoomMelt) | 68.6 | 66.7 | 0.04 s | Zeh Fernando |
| 89 | [HeartWipe](https://gl-transitions.com/editor/HeartWipe) | 68.5 | 65.8 | 0.18 s | gre |
| 90 | [RibbonTwist](https://gl-transitions.com/editor/RibbonTwist) | 67.9 | 65.6 | 0.18 s | gre |
| 91 | [BillowWipe](https://gl-transitions.com/editor/BillowWipe) | 66.0 | 50.9 | 0.03 s | gre |
| 92 | [CurvedWipe](https://gl-transitions.com/editor/CurvedWipe) | 65.9 | 65.7 | 0.03 s | gre |
| 93 | [CrossProcess](https://gl-transitions.com/editor/CrossProcess) | 64.1 | 63.9 | 0.03 s | gre |
| 94 | [Accordion](https://gl-transitions.com/editor/Accordion) | 63.4 | 61.4 | 0.09 s | gre |
| 95 | [StarWipe](https://gl-transitions.com/editor/StarWipe) | 63.4 | 59.7 | 0.15 s | Ben Lucas |
| 96 | [HsvFade](https://gl-transitions.com/editor/HsvFade) | 62.6 | 62.3 | 0.09 s | nwoeanhinnogaehr |
| 97 | [Tunnel](https://gl-transitions.com/editor/Tunnel) | 61.6 | 60.3 | 0.08 s | gre |
| 98 | [Reflow](https://gl-transitions.com/editor/Reflow) | 61.4 | 60.7 | 0.17 s | gre |
| 99 | [Mosaic](https://gl-transitions.com/editor/Mosaic) | 60.9 | 51.2 | 0.08 s | Xaychru |
| 100 | [PerlinDissolve](https://gl-transitions.com/editor/PerlinDissolve) ★ | 59.8 | 59.6 | 0.03 s | Rich Harris |
| 101 | [PlasmaDissolve](https://gl-transitions.com/editor/PlasmaDissolve) | 58.6 | 58.2 | 0.09 s | gre |
| 102 | [InvertedPageCurl](https://gl-transitions.com/editor/InvertedPageCurl) | 57.9 | 36.5 | 0.39 s | Hewlett-Packard |
| 103 | [ParallaxPush](https://gl-transitions.com/editor/ParallaxPush) | 57.5 | 53.4 | 0.30 s | gre |
| 104 | [Cleave](https://gl-transitions.com/editor/Cleave) | 57.2 | 55.1 | 0.06 s | gre |
| 105 | [Funnel](https://gl-transitions.com/editor/Funnel) | 57.2 | 54.7 | 0.03 s | gre |
| 106 | [KineticStripes](https://gl-transitions.com/editor/KineticStripes) | 57.1 | 56.9 | 0.14 s | gre |
| 107 | [Anodize](https://gl-transitions.com/editor/Anodize) | 56.8 | 56.3 | 0.03 s | gre |
| 108 | [CheckerWave](https://gl-transitions.com/editor/CheckerWave) | 56.6 | 55.7 | 0.09 s | gre |
| 109 | [SpotlightWipe](https://gl-transitions.com/editor/SpotlightWipe) | 54.8 | 54.6 | 0.13 s | gre |
| 110 | [DuotoneFade](https://gl-transitions.com/editor/DuotoneFade) | 54.5 | 54.3 | 0.03 s | gre |
| 111 | [StretchSlide](https://gl-transitions.com/editor/StretchSlide) | 54.4 | 50.0 | 0.10 s | gre |
| 112 | [TvTurnOff](https://gl-transitions.com/editor/TvTurnOff) | 54.0 | 53.0 | 0.16 s | gre |
| 113 | [PopIn](https://gl-transitions.com/editor/PopIn) | 53.9 | 52.8 | 0.10 s | gre |
| 114 | [CurtainRise](https://gl-transitions.com/editor/CurtainRise) | 53.6 | 44.9 | 0.04 s | gre |
| 115 | [LeafWipe](https://gl-transitions.com/editor/LeafWipe) | 53.3 | 52.8 | 0.08 s | @Flexi23 |
| 116 | [PixelStretch](https://gl-transitions.com/editor/PixelStretch) | 52.6 | 52.2 | 0.19 s | gre |
| 117 | [Nightfall](https://gl-transitions.com/editor/Nightfall) | 52.4 | 52.3 | 0.18 s | gre |
| 118 | [DarkAdapt](https://gl-transitions.com/editor/DarkAdapt) | 52.1 | 51.9 | 0.03 s | gre |
| 119 | [FlyEye](https://gl-transitions.com/editor/FlyEye) | 50.0 | 38.2 | 0.03 s | gre |
| 120 | [LensWipe](https://gl-transitions.com/editor/LensWipe) | 49.5 | 40.4 | 0.17 s | gre |
| 121 | [EchoSlide](https://gl-transitions.com/editor/EchoSlide) | 48.7 | 45.0 | 0.04 s | gre |
| 122 | [SpiralWipe](https://gl-transitions.com/editor/SpiralWipe) | 48.5 | 47.8 | 0.13 s | gre |
| 123 | [UndulatingBurnOut](https://gl-transitions.com/editor/UndulatingBurnOut) | 48.3 | 47.8 | 0.23 s | pthrasher |
| 124 | [MicroBrickCascade](https://gl-transitions.com/editor/MicroBrickCascade) | 46.9 | 46.8 | 0.12 s | Gilad Levi |
| 125 | [MoireWipe](https://gl-transitions.com/editor/MoireWipe) | 46.9 | 46.7 | 0.18 s | gre |
| 126 | [WaveTessellate](https://gl-transitions.com/editor/WaveTessellate) | 46.6 | 45.7 | 0.26 s | gre |
| 127 | [Filament](https://gl-transitions.com/editor/Filament) | 46.4 | 45.9 | 0.09 s | gre |
| 128 | [TvLostSignal](https://gl-transitions.com/editor/TvLostSignal) | 46.3 | 39.1 | 0.07 s | mernking (gitlab.com/Godswork) |
| 129 | [Sphere](https://gl-transitions.com/editor/Sphere) | 46.1 | 28.9 | 0.38 s | gre |
| 130 | [PhotoDevelop](https://gl-transitions.com/editor/PhotoDevelop) ★ | 46.0 | 45.9 | 0.09 s | gre |
| 131 | [SlitScan](https://gl-transitions.com/editor/SlitScan) | 44.0 | 43.8 | 0.18 s | gre |
| 132 | [Anaglyph](https://gl-transitions.com/editor/Anaglyph) | 43.9 | 40.1 | 0.08 s | gre |
| 133 | [Shockwave](https://gl-transitions.com/editor/Shockwave) | 43.6 | 43.5 | 0.19 s |  |
| 134 | [SlitStretch](https://gl-transitions.com/editor/SlitStretch) | 42.3 | 37.6 | 0.25 s | gre |
| 135 | [DiffuseDissolve](https://gl-transitions.com/editor/DiffuseDissolve) | 42.1 | 33.1 | 0.04 s | gre |
| 136 | [GlitchMemories](https://gl-transitions.com/editor/GlitchMemories) | 41.9 | 24.4 | 0.04 s | Gunnar Roth |
| 137 | [Honeycomb](https://gl-transitions.com/editor/Honeycomb) | 40.3 | 30.2 | 0.11 s | gre |
| 138 | [DotMatrix](https://gl-transitions.com/editor/DotMatrix) | 40.1 | 40.0 | 0.06 s | gre |
| 139 | [ProgressiveLoad](https://gl-transitions.com/editor/ProgressiveLoad) | 39.7 | 38.9 | 0.11 s | gre |
| 140 | [ColorPanelWipe](https://gl-transitions.com/editor/ColorPanelWipe) | 39.6 | 39.4 | 0.04 s | gre |
| 141 | [Snapshot](https://gl-transitions.com/editor/Snapshot) ★ | 39.5 | 38.4 | 0.04 s | gre |
| 142 | [InterlaceWipe](https://gl-transitions.com/editor/InterlaceWipe) | 39.0 | 29.2 | 0.11 s | gre |
| 143 | [Tinsel](https://gl-transitions.com/editor/Tinsel) | 37.5 | 31.1 | 0.17 s | gre |
| 144 | [PenroseWipe](https://gl-transitions.com/editor/PenroseWipe) | 37.3 | 37.0 | 0.17 s | gre |
| 145 | [Steamroll](https://gl-transitions.com/editor/Steamroll) | 37.2 | 37.1 | 0.14 s | gre |
| 146 | [Venn](https://gl-transitions.com/editor/Venn) | 36.5 | 36.5 | 0.17 s | gre |
| 147 | [WaterDrop](https://gl-transitions.com/editor/WaterDrop) ★ | 36.4 | 36.3 | 0.05 s | Paweł Płóciennik |
| 148 | [InsideCube](https://gl-transitions.com/editor/InsideCube) | 36.3 | 35.9 | 0.24 s | gre |
| 149 | [RingsWipe](https://gl-transitions.com/editor/RingsWipe) | 36.1 | 35.5 | 0.15 s | gre |
| 150 | [StereoViewer](https://gl-transitions.com/editor/StereoViewer) | 36.0 | 29.6 | 1.43 s | Ted Schundler |
| 151 | [SourceSink](https://gl-transitions.com/editor/SourceSink) | 35.6 | 35.5 | 0.18 s | gre |
| 152 | [CardSwipe](https://gl-transitions.com/editor/CardSwipe) | 35.3 | 32.6 | 0.05 s | gre |
| 153 | [Cube](https://gl-transitions.com/editor/Cube) | 34.5 | 32.6 | 0.06 s | gre |
| 154 | [LuminanceMelt](https://gl-transitions.com/editor/LuminanceMelt) | 34.1 | 32.5 | 0.15 s | 0gust1 |
| 155 | [Resurface](https://gl-transitions.com/editor/Resurface) | 33.8 | 33.5 | 0.18 s | gre |
| 156 | [EmptySlot](https://gl-transitions.com/editor/EmptySlot) | 33.6 | 31.4 | 0.11 s | gre |
| 157 | [GravityLens](https://gl-transitions.com/editor/GravityLens) | 33.5 | 14.1 | 0.17 s | gre |
| 158 | [RadarSweep](https://gl-transitions.com/editor/RadarSweep) | 33.2 | 33.0 | 0.21 s | gre |
| 159 | [TruchetWipe](https://gl-transitions.com/editor/TruchetWipe) | 33.0 | 33.0 | 0.17 s | gre |
| 160 | [Toggles](https://gl-transitions.com/editor/Toggles) | 33.0 | 32.9 | 0.22 s | gre |
| 161 | [CrazyParametricFun](https://gl-transitions.com/editor/CrazyParametricFun) | 32.5 | 29.4 | 0.08 s | mandubian |
| 162 | [FilmDissolve](https://gl-transitions.com/editor/FilmDissolve) | 32.4 | 32.2 | 0.05 s | gre |
| 163 | [PaperTear](https://gl-transitions.com/editor/PaperTear) ★ | 32.3 | 31.9 | 0.06 s | gre |
| 164 | [XorSquares](https://gl-transitions.com/editor/XorSquares) | 32.1 | 31.6 | 0.14 s | gre |
| 165 | [ButterflyWaveScrawler](https://gl-transitions.com/editor/ButterflyWaveScrawler) | 31.4 | 25.1 | 0.04 s | mandubian |
| 166 | [CardStunt](https://gl-transitions.com/editor/CardStunt) | 31.0 | 30.8 | 0.05 s | gre |
| 167 | [XorWipe](https://gl-transitions.com/editor/XorWipe) | 30.9 | 30.8 | 0.33 s | gre |
| 168 | [Captcha](https://gl-transitions.com/editor/Captcha) | 30.5 | 30.3 | 0.05 s | gre |
| 169 | [ParallaxSlices](https://gl-transitions.com/editor/ParallaxSlices) | 29.9 | 29.6 | 0.15 s | gre |
| 170 | [Doorway](https://gl-transitions.com/editor/Doorway) | 29.5 | 28.5 | 0.05 s | gre |
| 171 | [CircleBurst](https://gl-transitions.com/editor/CircleBurst) | 28.8 | 28.7 | 0.06 s | gre |
| 172 | [Tumble](https://gl-transitions.com/editor/Tumble) | 27.8 | 23.8 | 0.23 s | gre |
| 173 | [Tableau](https://gl-transitions.com/editor/Tableau) | 27.3 | 26.8 | 0.19 s | gre |
| 174 | [RainbowLanes](https://gl-transitions.com/editor/RainbowLanes) | 27.2 | 27.1 | 0.34 s | gre |
| 175 | [Capsules](https://gl-transitions.com/editor/Capsules) | 26.9 | 26.9 | 0.11 s | gre |
| 176 | [Woodcut](https://gl-transitions.com/editor/Woodcut) | 26.8 | 26.8 | 0.21 s | gre |
| 177 | [HorizontalHold](https://gl-transitions.com/editor/HorizontalHold) | 26.7 | 19.1 | 0.46 s | gre |
| 178 | [MarblingDissolve](https://gl-transitions.com/editor/MarblingDissolve) | 26.6 | 25.6 | 0.44 s | gre |
| 179 | [ForceField](https://gl-transitions.com/editor/ForceField) | 26.3 | 26.1 | 0.11 s | gre |
| 180 | [StippleDissolve](https://gl-transitions.com/editor/StippleDissolve) | 25.9 | 25.7 | 0.18 s | gre |
| 181 | [Buffering](https://gl-transitions.com/editor/Buffering) | 25.9 | 25.5 | 0.06 s | gre |
| 182 | [HoneycombFill](https://gl-transitions.com/editor/HoneycombFill) | 25.8 | 25.6 | 0.23 s | gre |
| 183 | [SlashSplit](https://gl-transitions.com/editor/SlashSplit) | 25.8 | 25.6 | 0.19 s | gre |
| 184 | [LiquidFill](https://gl-transitions.com/editor/LiquidFill) | 25.8 | 25.3 | 0.27 s | gre |
| 185 | [FalseReflection](https://gl-transitions.com/editor/FalseReflection) | 25.6 | 25.4 | 0.06 s | gre |
| 186 | [Knead](https://gl-transitions.com/editor/Knead) | 25.5 | 19.9 | 0.45 s | gre |
| 187 | [Kaleidoscope](https://gl-transitions.com/editor/Kaleidoscope) | 25.4 | 25.0 | 0.20 s | nwoeanhinnogaehr |
| 188 | [TvRoll](https://gl-transitions.com/editor/TvRoll) | 25.3 | 23.3 | 0.18 s | gre |
| 189 | [BookFlip](https://gl-transitions.com/editor/BookFlip) ★ | 24.9 | 19.4 | 0.08 s | hong |
| 190 | [BlockSlide](https://gl-transitions.com/editor/BlockSlide) | 24.4 | 23.5 | 0.08 s | gre |
| 191 | [HyperbolicMosaic](https://gl-transitions.com/editor/HyperbolicMosaic) | 24.3 | 20.9 | 0.26 s | gre |
| 192 | [Gape](https://gl-transitions.com/editor/Gape) | 23.9 | 23.6 | 0.07 s | gre |
| 193 | [StopMotion](https://gl-transitions.com/editor/StopMotion) | 23.8 | 16.3 | 0.28 s | gre |
| 194 | [Treemap](https://gl-transitions.com/editor/Treemap) | 23.6 | 23.4 | 0.29 s | gre |
| 195 | [Photocopy](https://gl-transitions.com/editor/Photocopy) | 23.6 | 23.2 | 0.29 s | gre |
| 196 | [Hologram](https://gl-transitions.com/editor/Hologram) | 23.0 | 21.1 | 0.23 s | gre |
| 197 | [EyeBlink](https://gl-transitions.com/editor/EyeBlink) | 23.0 | 13.0 | 0.17 s | gre |
| 198 | [SlitThread](https://gl-transitions.com/editor/SlitThread) | 22.9 | 19.6 | 0.46 s | gre |
| 199 | [CoinSettle](https://gl-transitions.com/editor/CoinSettle) | 22.8 | 22.3 | 0.07 s | gre |
| 200 | [DominoFall](https://gl-transitions.com/editor/DominoFall) | 22.4 | 17.8 | 0.09 s | gre |
| 201 | [BurnThrough](https://gl-transitions.com/editor/BurnThrough) | 22.3 | 22.3 | 0.07 s | liubailin2020@gmail.com |
| 202 | [Cymatics](https://gl-transitions.com/editor/Cymatics) | 22.0 | 21.7 | 0.07 s | gre |
| 203 | [GoldenSpiral](https://gl-transitions.com/editor/GoldenSpiral) | 21.9 | 21.8 | 0.07 s | gre |
| 204 | [Deinterleave](https://gl-transitions.com/editor/Deinterleave) | 21.9 | 20.9 | 0.09 s | gre |
| 205 | [Bottleneck](https://gl-transitions.com/editor/Bottleneck) | 21.8 | 14.5 | 0.05 s | gre |
| 206 | [SpeedLines](https://gl-transitions.com/editor/SpeedLines) | 21.6 | 21.5 | 0.30 s | gre |
| 207 | [Girih](https://gl-transitions.com/editor/Girih) | 21.5 | 21.5 | 0.07 s | gre |
| 208 | [GlitchFlicker](https://gl-transitions.com/editor/GlitchFlicker) | 21.4 | 19.4 | 0.08 s | bread |
| 209 | [ApertureWipe](https://gl-transitions.com/editor/ApertureWipe) | 20.5 | 20.4 | 0.07 s | gre |
| 210 | [Trellis](https://gl-transitions.com/editor/Trellis) | 20.4 | 20.0 | 0.49 s | gre |
| 211 | [ButterflyFlight](https://gl-transitions.com/editor/ButterflyFlight) | 20.3 | 18.7 | 0.07 s | gre |
| 212 | [GlitchBands](https://gl-transitions.com/editor/GlitchBands) | 20.1 | 17.1 | 0.03 s | Yoni Maltsman @friendlyspinach |
| 213 | [HandPlane](https://gl-transitions.com/editor/HandPlane) | 20.0 | 19.7 | 0.25 s | gre |
| 214 | [ReededGlass](https://gl-transitions.com/editor/ReededGlass) | 20.0 | 19.6 | 0.22 s | gre |
| 215 | [ShardPush](https://gl-transitions.com/editor/ShardPush) | 19.9 | 19.8 | 0.27 s | gre |
| 216 | [Clapperboard](https://gl-transitions.com/editor/Clapperboard) | 19.8 | 19.6 | 0.08 s | gre |
| 217 | [Pound](https://gl-transitions.com/editor/Pound) | 19.7 | 19.6 | 0.28 s | gre |
| 218 | [BoxClose](https://gl-transitions.com/editor/BoxClose) | 19.3 | 19.2 | 0.08 s | gre |
| 219 | [HerringboneFold](https://gl-transitions.com/editor/HerringboneFold) | 19.1 | 15.2 | 0.22 s | gre |
| 220 | [PrimaryLights](https://gl-transitions.com/editor/PrimaryLights) | 19.0 | 19.0 | 0.25 s | gre |
| 221 | [BadBytes](https://gl-transitions.com/editor/BadBytes) | 18.4 | 14.3 | 0.12 s | gre |
| 222 | [LavaLamp](https://gl-transitions.com/editor/LavaLamp) | 18.1 | 18.0 | 0.25 s | gre |
| 223 | [SplitFlap](https://gl-transitions.com/editor/SplitFlap) | 17.9 | 17.2 | 0.46 s | gre |
| 224 | [PowerKaleido](https://gl-transitions.com/editor/PowerKaleido) | 17.8 | 17.6 | 0.27 s | Boundless |
| 225 | [Ascii](https://gl-transitions.com/editor/Ascii) | 17.6 | 16.6 | 0.12 s | gre |
| 226 | [KeyholeWipe](https://gl-transitions.com/editor/KeyholeWipe) | 17.6 | 15.5 | 0.32 s | gre |
| 227 | [Gels](https://gl-transitions.com/editor/Gels) | 17.4 | 17.4 | 0.09 s | gre |
| 228 | [PaperFold](https://gl-transitions.com/editor/PaperFold) | 16.8 | 15.3 | 0.46 s | gre |
| 229 | [OffsetPrint](https://gl-transitions.com/editor/OffsetPrint) | 16.4 | 14.3 | 0.16 s | gre |
| 230 | [DiscCascade](https://gl-transitions.com/editor/DiscCascade) | 15.9 | 15.7 | 0.10 s | gre |
| 231 | [NailPolish](https://gl-transitions.com/editor/NailPolish) | 15.3 | 15.2 | 0.40 s | gre |
| 232 | [GlitchDisplace](https://gl-transitions.com/editor/GlitchDisplace) | 15.0 | 9.7 | 0.13 s | Matt DesLauriers |
| 233 | [Morph](https://gl-transitions.com/editor/Morph) | 14.9 | 13.7 | 0.12 s | paniq |
| 234 | [SlotReels](https://gl-transitions.com/editor/SlotReels) | 14.8 | 11.4 | 0.36 s | gre |
| 235 | [Oscilloscope](https://gl-transitions.com/editor/Oscilloscope) | 14.5 | 14.5 | 0.23 s | gre |
| 236 | [CornerPin](https://gl-transitions.com/editor/CornerPin) | 14.5 | 14.3 | 0.14 s | gre |
| 237 | [Highlighter](https://gl-transitions.com/editor/Highlighter) | 14.3 | 14.2 | 0.33 s | gre |
| 238 | [WaterWindow](https://gl-transitions.com/editor/WaterWindow) | 14.3 | 14.1 | 0.32 s | gre |
| 239 | [Somersault](https://gl-transitions.com/editor/Somersault) | 14.1 | 10.8 | 0.32 s | gre |
| 240 | [EdgeGlow](https://gl-transitions.com/editor/EdgeGlow) | 14.0 | 13.9 | 0.09 s | Woohyun Kim |
| 241 | [WallFlyby](https://gl-transitions.com/editor/WallFlyby) | 13.5 | 10.3 | 0.44 s | gre |
| 242 | [TripleMatch](https://gl-transitions.com/editor/TripleMatch) | 13.1 | 11.6 | 0.35 s | gre |
| 243 | [Halftone](https://gl-transitions.com/editor/Halftone) | 13.0 | 12.9 | 0.30 s | gre |
| 244 | [Blueprint](https://gl-transitions.com/editor/Blueprint) | 12.8 | 12.8 | 0.11 s | gre |
| 245 | [DamBreak](https://gl-transitions.com/editor/DamBreak) | 12.7 | 12.6 | 0.16 s | gre |
| 246 | [Bullseyes](https://gl-transitions.com/editor/Bullseyes) | 12.3 | 8.9 | 0.08 s | gre |
| 247 | [Prisms](https://gl-transitions.com/editor/Prisms) | 12.2 | 11.4 | 0.33 s | gre |
| 248 | [VhsTracking](https://gl-transitions.com/editor/VhsTracking) | 11.5 | 10.1 | 0.40 s | gre |
| 249 | [RingSpin](https://gl-transitions.com/editor/RingSpin) | 11.5 | 6.2 | 0.56 s | gre |
| 250 | [Orizome](https://gl-transitions.com/editor/Orizome) | 11.4 | 11.4 | 0.31 s | gre |
| 251 | [Flutter](https://gl-transitions.com/editor/Flutter) | 11.3 | 10.8 | 0.12 s | gre |
| 252 | [SplitDiopter](https://gl-transitions.com/editor/SplitDiopter) | 11.3 | 10.3 | 0.32 s | gre |
| 253 | [BlockCover](https://gl-transitions.com/editor/BlockCover) | 11.2 | 7.3 | 0.23 s | gre |
| 254 | [Runway](https://gl-transitions.com/editor/Runway) | 10.8 | 9.8 | 0.32 s | gre |
| 255 | [DropHop](https://gl-transitions.com/editor/DropHop) | 10.4 | 10.4 | 0.18 s | gre |
| 256 | [Viewfinder](https://gl-transitions.com/editor/Viewfinder) | 10.2 | 7.9 | 0.31 s | gre |
| 257 | [ScratchOff](https://gl-transitions.com/editor/ScratchOff) | 10.1 | 10.0 | 0.45 s | gre |
| 258 | [Curdle](https://gl-transitions.com/editor/Curdle) | 10.0 | 10.0 | 0.17 s | gre |
| 259 | [ColorFields](https://gl-transitions.com/editor/ColorFields) | 9.8 | 9.8 | 0.14 s | gre |
| 260 | [CodeRain](https://gl-transitions.com/editor/CodeRain) | 9.7 | 9.7 | 0.19 s | gre |
| 261 | [Snap](https://gl-transitions.com/editor/Snap) | 9.6 | 9.4 | 0.38 s | gre |
| 262 | [HingedSquares](https://gl-transitions.com/editor/HingedSquares) | 9.6 | 9.2 | 0.40 s | gre |
| 263 | [ColorCoords](https://gl-transitions.com/editor/ColorCoords) | 9.6 | 6.4 | 0.12 s | haiyoucuv |
| 264 | [PaintBucket](https://gl-transitions.com/editor/PaintBucket) | 9.4 | 9.3 | 0.30 s | gre |
| 265 | [Streamgraph](https://gl-transitions.com/editor/Streamgraph) | 9.4 | 9.3 | 0.45 s | gre |
| 266 | [CubistSplit](https://gl-transitions.com/editor/CubistSplit) | 9.2 | 9.1 | 0.14 s | gre |
| 267 | [Ladle](https://gl-transitions.com/editor/Ladle) | 9.2 | 7.9 | 0.27 s | gre |
| 268 | [Atom](https://gl-transitions.com/editor/Atom) | 8.8 | 8.8 | 0.15 s | gre |
| 269 | [HilbertWipe](https://gl-transitions.com/editor/HilbertWipe) | 8.6 | 8.6 | 0.36 s | gre |
| 270 | [ColorPowder](https://gl-transitions.com/editor/ColorPowder) | 8.4 | 8.4 | 0.22 s | gre |
| 271 | [LedWall](https://gl-transitions.com/editor/LedWall) | 8.4 | 7.9 | 0.42 s | gre |
| 272 | [SandThrough](https://gl-transitions.com/editor/SandThrough) | 8.3 | 8.3 | 0.48 s | gre |
| 273 | [Luminol](https://gl-transitions.com/editor/Luminol) | 8.2 | 8.1 | 0.39 s | gre |
| 274 | [ShadowPlay](https://gl-transitions.com/editor/ShadowPlay) | 8.1 | 6.2 | 0.45 s | gre |
| 275 | [FilmStrip](https://gl-transitions.com/editor/FilmStrip) | 7.8 | 5.3 | 0.05 s | gre |
| 276 | [SpiralLines](https://gl-transitions.com/editor/SpiralLines) | 7.2 | 6.8 | 0.50 s | gre |
| 277 | [PuzzleCube](https://gl-transitions.com/editor/PuzzleCube) | 6.9 | 4.9 | 0.90 s | gre |
| 278 | [ArcLeaps](https://gl-transitions.com/editor/ArcLeaps) | 6.7 | 4.5 | 0.13 s | gre |
| 279 | [Whirl](https://gl-transitions.com/editor/Whirl) | 6.6 | 5.2 | 0.42 s | gre |
| 280 | [DefocusBlur](https://gl-transitions.com/editor/DefocusBlur) | 6.4 | 3.5 | 0.09 s | Sergey Kosarevsky |
| 281 | [ShutterWipe](https://gl-transitions.com/editor/ShutterWipe) | 6.3 | 6.2 | 0.55 s | gre |
| 282 | [Perforate](https://gl-transitions.com/editor/Perforate) | 6.3 | 5.8 | 0.48 s | gre |
| 283 | [CylinderRoll](https://gl-transitions.com/editor/CylinderRoll) | 6.2 | 4.8 | 0.17 s | gre |
| 284 | [CardDeal](https://gl-transitions.com/editor/CardDeal) | 6.2 | 4.1 | 0.07 s | gre |
| 285 | [LayoutGrid](https://gl-transitions.com/editor/LayoutGrid) | 6.1 | 6.0 | 0.37 s | gre |
| 286 | [IrisFold](https://gl-transitions.com/editor/IrisFold) | 6.1 | 3.7 | 0.14 s | gre |
| 287 | [Pointillism](https://gl-transitions.com/editor/Pointillism) | 5.9 | 5.9 | 0.54 s | gre |
| 288 | [GreaseSpots](https://gl-transitions.com/editor/GreaseSpots) | 5.9 | 5.8 | 0.63 s | gre |
| 289 | [Primitives](https://gl-transitions.com/editor/Primitives) | 5.8 | 5.8 | 0.51 s | gre |
| 290 | [MarbleRace](https://gl-transitions.com/editor/MarbleRace) | 5.8 | 5.5 | 0.44 s | gre |
| 291 | [StrobeToss](https://gl-transitions.com/editor/StrobeToss) | 5.8 | 3.9 | 0.98 s | gre |
| 292 | [Whittle](https://gl-transitions.com/editor/Whittle) | 5.7 | 4.5 | 0.57 s | gre |
| 293 | [Kite](https://gl-transitions.com/editor/Kite) | 5.6 | 5.3 | 0.54 s | gre |
| 294 | [GoldenHour](https://gl-transitions.com/editor/GoldenHour) ★ | 5.3 | 5.3 | 0.28 s | gre |
| 295 | [GlassPills](https://gl-transitions.com/editor/GlassPills) | 5.2 | 4.5 | 0.26 s | gre |
| 296 | [QuadtreeBlocks](https://gl-transitions.com/editor/QuadtreeBlocks) | 5.2 | 3.2 | 0.74 s | gre |
| 297 | [Umbrella](https://gl-transitions.com/editor/Umbrella) | 5.2 | 2.9 | 0.77 s | gre |
| 298 | [Undercover](https://gl-transitions.com/editor/Undercover) | 5.1 | 2.7 | 0.34 s | gre |
| 299 | [WaterfallWipe](https://gl-transitions.com/editor/WaterfallWipe) | 5.1\* | 2.5 | 0.26 s | gre |
| 300 | [StickySplit](https://gl-transitions.com/editor/StickySplit) | 5.0\* | 2.2 | 0.27 s | gre |
| 301 | [Swirl](https://gl-transitions.com/editor/Swirl) | 4.9 | 4.1 | 0.53 s | Sergey Kosarevsky |
| 302 | [Torsion](https://gl-transitions.com/editor/Torsion) | 4.9 | 3.5 | 0.40 s | gre |
| 303 | [Gallery](https://gl-transitions.com/editor/Gallery) ★ | 4.7 | 3.6 | 0.16 s | gre |
| 304 | [Sparkler](https://gl-transitions.com/editor/Sparkler) | 4.5\* | 2.4 | 0.21 s | gre |
| 305 | [MotionDrift](https://gl-transitions.com/editor/MotionDrift) | 4.3 | 3.8 | 0.29 s | gre |
| 306 | [Vaporize](https://gl-transitions.com/editor/Vaporize) | 4.3 | 2.6 | 0.71 s | gre |
| 307 | [ScreenPrintWipe](https://gl-transitions.com/editor/ScreenPrintWipe) | 4.3\* | 2.2 | 0.68 s | gre |
| 308 | [RodCoils](https://gl-transitions.com/editor/RodCoils) | 4.2 | 4.0 | 0.58 s | gre |
| 309 | [Globe](https://gl-transitions.com/editor/Globe) | 4.2\* | 2.1 | 0.13 s | gre |
| 310 | [GlitterDissolve](https://gl-transitions.com/editor/GlitterDissolve) | 4.1 | 3.4 | 0.26 s | gre |
| 311 | [WhipPan](https://gl-transitions.com/editor/WhipPan) | 4.1\* | 2.3 | 0.51 s | gre |
| 312 | [LensFlare](https://gl-transitions.com/editor/LensFlare) | 4.1\* | 1.4 | 0.66 s | gre |
| 313 | [EqualizerWipe](https://gl-transitions.com/editor/EqualizerWipe) | 4.0 | 4.0 | 0.35 s | gre |
| 314 | [SlideProjector](https://gl-transitions.com/editor/SlideProjector) | 4.0 | 3.4 | 0.55 s | gre |
| 315 | [Cloisonne](https://gl-transitions.com/editor/Cloisonne) | 3.9 | 3.8 | 0.31 s | gre |
| 316 | [WaveWipe](https://gl-transitions.com/editor/WaveWipe) | 3.9 | 3.8 | 0.67 s | gre |
| 317 | [PinchLift](https://gl-transitions.com/editor/PinchLift) | 3.9\* | 2.3 | 0.56 s | gre |
| 318 | [Crankshaft](https://gl-transitions.com/editor/Crankshaft) | 3.8 | 3.6 | 0.30 s | gre |
| 319 | [PaperLayers](https://gl-transitions.com/editor/PaperLayers) | 3.8 | 2.6 | 0.46 s | gre |
| 320 | [HandPrints](https://gl-transitions.com/editor/HandPrints) | 3.8\* | 2.3 | 0.43 s | gre |
| 321 | [OutlineTear](https://gl-transitions.com/editor/OutlineTear) | 3.7 | 3.6 | 0.71 s | gre |
| 322 | [WhipSpin](https://gl-transitions.com/editor/WhipSpin) | 3.6 | 2.8 | 0.33 s | gre |
| 323 | [Whirlwind](https://gl-transitions.com/editor/Whirlwind) | 3.6 | 2.7 | 0.31 s | gre |
| 324 | [FullHouse](https://gl-transitions.com/editor/FullHouse) | 3.5 | 3.5 | 0.37 s | gre |
| 325 | [LaserClean](https://gl-transitions.com/editor/LaserClean) | 3.5 | 3.4 | 0.73 s | gre |
| 326 | [Shred](https://gl-transitions.com/editor/Shred) | 3.5 | 3.1 | 0.70 s | gre |
| 327 | [Chrysanthemum](https://gl-transitions.com/editor/Chrysanthemum) | 3.5 | 2.6 | 0.13 s | gre |
| 328 | [LensPush](https://gl-transitions.com/editor/LensPush) | 3.4 | 2.8 | 0.31 s | gre |
| 329 | [LightRays](https://gl-transitions.com/editor/LightRays) | 3.4\* | 2.4 | 0.59 s | gre |
| 330 | [GlintDissolve](https://gl-transitions.com/editor/GlintDissolve) | 3.4\* | 1.7 | 0.43 s | gre |
| 331 | [Stratify](https://gl-transitions.com/editor/Stratify) | 3.3 | 2.8 | 0.47 s | gre |
| 332 | [PointCharges](https://gl-transitions.com/editor/PointCharges) | 3.3 | 2.6 | 0.59 s | gre |
| 333 | [NeonTrails](https://gl-transitions.com/editor/NeonTrails) | 3.3\* | 2.3 | 0.60 s | gre |
| 334 | [Simmer](https://gl-transitions.com/editor/Simmer) | 3.3\* | 2.1 | 0.67 s | gre |
| 335 | [GalacticYear](https://gl-transitions.com/editor/GalacticYear) | 3.3\* | 1.7 | 0.22 s | gre |
| 336 | [SmokeDissolve](https://gl-transitions.com/editor/SmokeDissolve) | 3.3\* | 1.7 | 0.79 s | gre |
| 337 | [Gliders](https://gl-transitions.com/editor/Gliders) | 3.2 | 3.2 | 0.36 s | gre |
| 338 | [Reentry](https://gl-transitions.com/editor/Reentry) | 3.2\* | 2.4 | 0.53 s | gre |
| 339 | [RoughToFine](https://gl-transitions.com/editor/RoughToFine) | 3.2\* | 2.4 | 0.52 s | gre |
| 340 | [Refraction](https://gl-transitions.com/editor/Refraction) | 3.2\* | 2.3 | 0.64 s | gre |
| 341 | [Faint](https://gl-transitions.com/editor/Faint) | 3.2\* | 2.0 | 0.52 s | gre |
| 342 | [Swim](https://gl-transitions.com/editor/Swim) | 3.1 | 2.9 | 0.67 s | gre |
| 343 | [TriangleFlip](https://gl-transitions.com/editor/TriangleFlip) | 3.1\* | 2.4 | 1.51 s | gre |
| 344 | [Multitude](https://gl-transitions.com/editor/Multitude) | 3.1\* | 1.9 | 0.51 s | gre |
| 345 | [JacobsLadder](https://gl-transitions.com/editor/JacobsLadder) | 3.0 | 3.0 | 0.79 s | gre |
| 346 | [Subdivide](https://gl-transitions.com/editor/Subdivide) | 3.0 | 3.0 | 0.92 s | gre |
| 347 | [GlassRelief](https://gl-transitions.com/editor/GlassRelief) | 3.0 | 2.9 | 0.36 s | gre |
| 348 | [CrossZoom](https://gl-transitions.com/editor/CrossZoom) | 3.0\* | 2.1 | 0.25 s | rectalogic |
| 349 | [Clothesline](https://gl-transitions.com/editor/Clothesline) | 2.9 | 2.6 | 0.45 s | gre |
| 350 | [Undulate](https://gl-transitions.com/editor/Undulate) | 2.9 | 2.6 | 0.82 s | gre |
| 351 | [Revolve](https://gl-transitions.com/editor/Revolve) | 2.9\* | 2.4 | 0.42 s | bread |
| 352 | [SkyLanterns](https://gl-transitions.com/editor/SkyLanterns) | 2.9\* | 2.4 | 0.78 s | gre |
| 353 | [WarpSpeed](https://gl-transitions.com/editor/WarpSpeed) | 2.9\* | 1.9 | 0.76 s | gre |
| 354 | [CellDissolve](https://gl-transitions.com/editor/CellDissolve) | 2.8 | 2.7 | 0.45 s | gre |
| 355 | [CryoJets](https://gl-transitions.com/editor/CryoJets) | 2.7 | 2.7 | 0.47 s | gre |
| 356 | [Kolam](https://gl-transitions.com/editor/Kolam) | 2.7 | 2.7 | 1.43 s | gre |
| 357 | [CirclePacking](https://gl-transitions.com/editor/CirclePacking) | 2.7 | 2.6 | 0.46 s | gre |
| 358 | [Bumpers](https://gl-transitions.com/editor/Bumpers) | 2.7\* | 2.5 | 0.39 s | gre |
| 359 | [Merger](https://gl-transitions.com/editor/Merger) | 2.7 | 2.5 | 0.92 s | gre |
| 360 | [Blossom](https://gl-transitions.com/editor/Blossom) | 2.7\* | 2.4 | 0.43 s | gre |
| 361 | [Spectrum](https://gl-transitions.com/editor/Spectrum) | 2.7\* | 2.4 | 0.48 s | gre |
| 362 | [LissajousTiles](https://gl-transitions.com/editor/LissajousTiles) | 2.7\* | 2.3 | 0.66 s | Boundless <info@boundless-beta.com> |
| 363 | [WhipTilt](https://gl-transitions.com/editor/WhipTilt) | 2.7\* | 2.3 | 0.46 s | gre |
| 364 | [FilmLeader](https://gl-transitions.com/editor/FilmLeader) | 2.7\* | 2.2 | 0.38 s | gre |
| 365 | [StripDatamoshGlitch](https://gl-transitions.com/editor/StripDatamoshGlitch) | 2.7\* | 2.0 | 0.87 s | bread |
| 366 | [ImpactFrames](https://gl-transitions.com/editor/ImpactFrames) | 2.7\* | 1.2 | 0.97 s | gre |
| 367 | [Choppy](https://gl-transitions.com/editor/Choppy) | 2.6 | 2.5 | 0.41 s | gre |
| 368 | [Soak](https://gl-transitions.com/editor/Soak) | 2.6\* | 2.3 | 0.76 s | gre |
| 369 | [SpectralTrails](https://gl-transitions.com/editor/SpectralTrails) | 2.6\* | 2.3 | 0.52 s | gre |
| 370 | [FlameWipe](https://gl-transitions.com/editor/FlameWipe) | 2.6\* | 2.0 | 0.35 s | gre |
| 371 | [BentRays](https://gl-transitions.com/editor/BentRays) | 2.5\* | 2.5 | 0.48 s | gre |
| 372 | [BokehDissolve](https://gl-transitions.com/editor/BokehDissolve) ★ | 2.5\* | 2.2 | 0.43 s | gre |
| 373 | [Denoise](https://gl-transitions.com/editor/Denoise) | 2.5\* | 1.7 | 0.33 s | gre |
| 374 | [SnowballFight](https://gl-transitions.com/editor/SnowballFight) | 2.5\* | 1.5 | 0.95 s | gre |
| 375 | [TangentMotionBlur](https://gl-transitions.com/editor/TangentMotionBlur) | 2.5\* | 1.0 | 0.86 s | chenkai |
| 376 | [Donut](https://gl-transitions.com/editor/Donut) | 2.4\* | 2.4 | 0.77 s | gre |
| 377 | [JacquardWeave](https://gl-transitions.com/editor/JacquardWeave) | 2.4\* | 2.4 | 0.81 s | gre |
| 378 | [SkiTracks](https://gl-transitions.com/editor/SkiTracks) | 2.4\* | 2.4 | 0.92 s | gre |
| 379 | [QuadTurn](https://gl-transitions.com/editor/QuadTurn) | 2.4\* | 2.3 | 1.02 s | gre |
| 380 | [LightStreaks](https://gl-transitions.com/editor/LightStreaks) | 2.4\* | 1.8 | 0.67 s | gre |
| 381 | [RainPuddle](https://gl-transitions.com/editor/RainPuddle) | 2.3\* | 2.3 | 0.67 s | gre |
| 382 | [Rebound](https://gl-transitions.com/editor/Rebound) | 2.3\* | 2.3 | 0.78 s | gre |
| 383 | [Recast](https://gl-transitions.com/editor/Recast) | 2.3\* | 2.3 | 0.52 s | gre |
| 384 | [GridFlip](https://gl-transitions.com/editor/GridFlip) | 2.2\* | 2.2 | 0.87 s | TimDonselaar |
| 385 | [Grisaille](https://gl-transitions.com/editor/Grisaille) | 2.2\* | 2.2 | 0.90 s | gre |
| 386 | [PaperPlane](https://gl-transitions.com/editor/PaperPlane) | 2.2\* | 2.2 | 2.00 s | gre |
| 387 | [Wormhole](https://gl-transitions.com/editor/Wormhole) | 2.2\* | 1.6 | 1.47 s | gre |
| 388 | [MeltedCrayons](https://gl-transitions.com/editor/MeltedCrayons) | 2.1\* | 2.1 | 1.22 s | gre |
| 389 | [ProjectorThrow](https://gl-transitions.com/editor/ProjectorThrow) | 2.1\* | 2.1 | 0.65 s | gre |
| 390 | [Snowflake](https://gl-transitions.com/editor/Snowflake) | 2.1\* | 2.1 | 1.38 s | gre |
| 391 | [PlasmaGlobe](https://gl-transitions.com/editor/PlasmaGlobe) | 2.0\* | 2.0 | 1.18 s | gre |
| 392 | [SparkCurtain](https://gl-transitions.com/editor/SparkCurtain) | 2.0\* | 2.0 | 0.90 s | gre |
| 393 | [SketchDissolve](https://gl-transitions.com/editor/SketchDissolve) | 1.9\* | 1.9 | 0.97 s | gre |
| 394 | [TigerEye](https://gl-transitions.com/editor/TigerEye) | 1.9\* | 1.9 | 1.25 s | gre |
| 395 | [Centrifuge](https://gl-transitions.com/editor/Centrifuge) | 1.8\* | 1.8 | 0.63 s | gre |
| 396 | [Dunk](https://gl-transitions.com/editor/Dunk) | 1.8\* | 1.8 | 0.60 s | gre |
| 397 | [ShoreWash](https://gl-transitions.com/editor/ShoreWash) | 1.8\* | 1.8 | 1.41 s | gre |
| 398 | [Unstack](https://gl-transitions.com/editor/Unstack) | 1.8\* | 1.8 | 0.92 s | gre |
| 399 | [PosterPaste](https://gl-transitions.com/editor/PosterPaste) | 1.8\* | 1.1 | 2.27 s | gre |
| 400 | [GeometricCollage](https://gl-transitions.com/editor/GeometricCollage) | 1.7\* | 1.7 | 0.80 s | gre |
| 401 | [OutlineFill](https://gl-transitions.com/editor/OutlineFill) | 1.7\* | 1.7 | 0.78 s | gre |
| 402 | [Vortex](https://gl-transitions.com/editor/Vortex) | 1.7\* | 1.0 | 1.13 s | gre |
| 403 | [KickSnare](https://gl-transitions.com/editor/KickSnare) | 1.7\* | 0.9 | 0.49 s | gre |
| 404 | [BloomDissolve](https://gl-transitions.com/editor/BloomDissolve) | 1.7\* | 0.8 | 0.45 s | gre |
| 405 | [BlackLight](https://gl-transitions.com/editor/BlackLight) | 1.6\* | 1.6 | 0.72 s | gre |
| 406 | [CropCircles](https://gl-transitions.com/editor/CropCircles) | 1.6\* | 1.6 | 0.72 s | gre |
| 407 | [FacetedGlass](https://gl-transitions.com/editor/FacetedGlass) | 1.6\* | 1.6 | 0.74 s | gre |
| 408 | [Puzzle](https://gl-transitions.com/editor/Puzzle) | 1.6\* | 1.6 | 1.32 s | gre |
| 409 | [TileConveyor](https://gl-transitions.com/editor/TileConveyor) | 1.6\* | 1.6 | 1.14 s | gre |
| 410 | [SplatterWipe](https://gl-transitions.com/editor/SplatterWipe) | 1.6\* | 0.9 | 1.19 s | gre |
| 411 | [FrostWipe](https://gl-transitions.com/editor/FrostWipe) ★ | 1.6\* | 0.8 | 0.27 s | gre |
| 412 | [BrushWipe](https://gl-transitions.com/editor/BrushWipe) | 1.5\* | 1.5 | 0.76 s | gre |
| 413 | [FoilBalloon](https://gl-transitions.com/editor/FoilBalloon) | 1.5\* | 1.5 | 0.76 s | gre |
| 414 | [HeatHaze](https://gl-transitions.com/editor/HeatHaze) | 1.5\* | 1.5 | 1.47 s | gre |
| 415 | [LightWipe](https://gl-transitions.com/editor/LightWipe) | 1.5\* | 1.5 | 1.14 s | gre |
| 416 | [LightningRift](https://gl-transitions.com/editor/LightningRift) | 1.5\* | 0.8 | 0.88 s | gre |
| 417 | [FilmBurn](https://gl-transitions.com/editor/FilmBurn) | 1.3\* | 1.3 | 0.85 s | Anastasia Dunbar |
| 418 | [HueDepth](https://gl-transitions.com/editor/HueDepth) | 1.3\* | 1.3 | 1.24 s | gre |
| 419 | [AccretionDisk](https://gl-transitions.com/editor/AccretionDisk) | 1.2\* | 1.2 | 1.06 s | gre |
| 420 | [SoapFilm](https://gl-transitions.com/editor/SoapFilm) | 1.2\* | 1.2 | 1.44 s | gre |
| 421 | [TileRings](https://gl-transitions.com/editor/TileRings) | 1.2\* | 1.2 | 1.26 s | gre |
| 422 | [WatercolorDissolve](https://gl-transitions.com/editor/WatercolorDissolve) ★ | 1.2\* | 1.2 | 1.03 s | gre |
| 423 | [PaintDissolve](https://gl-transitions.com/editor/PaintDissolve) | 1.2\* | 0.6 | 9.03 s | gre |
| 424 | [FiveTriangles](https://gl-transitions.com/editor/FiveTriangles) | 1.1\* | 1.1 | 0.92 s | gre |
| 425 | [FlameJets](https://gl-transitions.com/editor/FlameJets) | 1.1\* | 1.1 | 0.97 s | gre |
| 426 | [FurShake](https://gl-transitions.com/editor/FurShake) | 1.1\* | 1.1 | 0.97 s | gre |
| 427 | [SlidingGrid](https://gl-transitions.com/editor/SlidingGrid) | 1.1\* | 1.1 | 1.76 s | gre |
| 428 | [TwinDragons](https://gl-transitions.com/editor/TwinDragons) | 1.1\* | 1.1 | 1.77 s | gre |
| 429 | [Bite](https://gl-transitions.com/editor/Bite) | 1.1\* | 0.6 | 0.33 s | gre |
| 430 | [AirShow](https://gl-transitions.com/editor/AirShow) | 1.0\* | 1.0 | 1.05 s | gre |
| 431 | [Coalesce](https://gl-transitions.com/editor/Coalesce) | 1.0\* | 1.0 | 1.22 s | gre |
| 432 | [GoldenAngle](https://gl-transitions.com/editor/GoldenAngle) | 1.0\* | 1.0 | 1.05 s | gre |
| 433 | [HeatShrink](https://gl-transitions.com/editor/HeatShrink) | 1.0\* | 1.0 | 1.35 s | gre |
| 434 | [HoneyDrip](https://gl-transitions.com/editor/HoneyDrip) | 1.0\* | 1.0 | 1.81 s | gre |
| 435 | [Swell](https://gl-transitions.com/editor/Swell) | 1.0\* | 1.0 | 1.63 s | gre |
| 436 | [Wrench](https://gl-transitions.com/editor/Wrench) | 1.0\* | 1.0 | 2.13 s | gre |
| 437 | [Bleach](https://gl-transitions.com/editor/Bleach) | 0.9\* | 0.9 | 1.18 s | gre |
| 438 | [Disintegrate](https://gl-transitions.com/editor/Disintegrate) | 0.9\* | 0.9 | 1.14 s | gre |
| 439 | [ComicPanels](https://gl-transitions.com/editor/ComicPanels) | 0.9\* | 0.5 | 0.46 s | gre |
| 440 | [OutlineCrumble](https://gl-transitions.com/editor/OutlineCrumble) | 0.8\* | 0.8 | 2.00 s | gre |
| 441 | [Physarum](https://gl-transitions.com/editor/Physarum) | 0.8\* | 0.8 | 1.87 s | gre |
| 442 | [Sandblast](https://gl-transitions.com/editor/Sandblast) | 0.8\* | 0.8 | 1.93 s | gre |
| 443 | [SoapDrop](https://gl-transitions.com/editor/SoapDrop) | 0.8\* | 0.8 | 1.93 s | gre |
| 444 | [Arcing](https://gl-transitions.com/editor/Arcing) | 0.7\* | 0.7 | 1.61 s | gre |
| 445 | [Braid](https://gl-transitions.com/editor/Braid) | 0.7\* | 0.7 | 1.58 s | gre |
| 446 | [CameraShake](https://gl-transitions.com/editor/CameraShake) | 0.7\* | 0.7 | 1.46 s | gre |
| 447 | [Neurons](https://gl-transitions.com/editor/Neurons) | 0.7\* | 0.7 | 2.13 s | gre |
| 448 | [BrickCollapse](https://gl-transitions.com/editor/BrickCollapse) | 0.6\* | 0.6 | 1.15 s | gre |
| 449 | [Craze](https://gl-transitions.com/editor/Craze) | 0.6\* | 0.6 | 1.73 s | gre |
| 450 | [Crumple](https://gl-transitions.com/editor/Crumple) | 0.6\* | 0.6 | 1.92 s | gre |
| 451 | [Downburst](https://gl-transitions.com/editor/Downburst) | 0.6\* | 0.6 | 0.79 s | gre |
| 452 | [Drape](https://gl-transitions.com/editor/Drape) | 0.6\* | 0.6 | 1.44 s | gre |
| 453 | [TileShuffle](https://gl-transitions.com/editor/TileShuffle) | 0.6\* | 0.6 | 1.43 s | gre |
| 454 | [Unbox](https://gl-transitions.com/editor/Unbox) | 0.6\* | 0.6 | 2.20 s | gre |
| 455 | [Alike](https://gl-transitions.com/editor/Alike) | 0.5\* | 0.5 | 2.40 s | gre |
| 456 | [BeadUp](https://gl-transitions.com/editor/BeadUp) | 0.5\* | 0.5 | 1.92 s | gre |
| 457 | [Champagne](https://gl-transitions.com/editor/Champagne) | 0.5\* | 0.5 | 2.46 s | gre |
| 458 | [CloudBanks](https://gl-transitions.com/editor/CloudBanks) | 0.5\* | 0.5 | 2.61 s | gre |
| 459 | [CloudDive](https://gl-transitions.com/editor/CloudDive) | 0.5\* | 0.5 | 1.24 s | gre |
| 460 | [Condensation](https://gl-transitions.com/editor/Condensation) | 0.5\* | 0.5 | 2.51 s | gre |
| 461 | [CorePunch](https://gl-transitions.com/editor/CorePunch) | 0.5\* | 0.5 | 0.96 s | gre |
| 462 | [Drench](https://gl-transitions.com/editor/Drench) | 0.5\* | 0.5 | 2.03 s | gre |
| 463 | [EuclidSquares](https://gl-transitions.com/editor/EuclidSquares) | 0.5\* | 0.5 | 2.36 s | gre |
| 464 | [FieldReversal](https://gl-transitions.com/editor/FieldReversal) | 0.5\* | 0.5 | 2.07 s | gre |
| 465 | [FlowDissolve](https://gl-transitions.com/editor/FlowDissolve) | 0.5\* | 0.5 | 2.44 s | gre |
| 466 | [FoldedInk](https://gl-transitions.com/editor/FoldedInk) | 0.5\* | 0.5 | 2.19 s | gre |
| 467 | [GooeyWipe](https://gl-transitions.com/editor/GooeyWipe) | 0.5\* | 0.5 | 2.05 s | gre |
| 468 | [Headlong](https://gl-transitions.com/editor/Headlong) | 0.5\* | 0.5 | 2.21 s | gre |
| 469 | [IceFerns](https://gl-transitions.com/editor/IceFerns) | 0.5\* | 0.5 | 1.41 s | gre |
| 470 | [Inchworm](https://gl-transitions.com/editor/Inchworm) | 0.5\* | 0.5 | 1.35 s | gre |
| 471 | [InkBleed](https://gl-transitions.com/editor/InkBleed) ★ | 0.5\* | 0.5 | 1.48 s | gre |
| 472 | [Jackhammer](https://gl-transitions.com/editor/Jackhammer) | 0.5\* | 0.5 | 2.40 s | gre |
| 473 | [JetStreams](https://gl-transitions.com/editor/JetStreams) | 0.5\* | 0.5 | 2.58 s | gre |
| 474 | [Lichen](https://gl-transitions.com/editor/Lichen) | 0.5\* | 0.5 | 1.57 s | gre |
| 475 | [LichtenbergBurn](https://gl-transitions.com/editor/LichtenbergBurn) | 0.5\* | 0.5 | 1.20 s | gre |
| 476 | [LightningFlash](https://gl-transitions.com/editor/LightningFlash) | 0.5\* | 0.5 | 2.53 s | gre |
| 477 | [Linkup](https://gl-transitions.com/editor/Linkup) | 0.5\* | 0.5 | 2.38 s | gre |
| 478 | [Minesweeper](https://gl-transitions.com/editor/Minesweeper) | 0.5\* | 0.5 | 1.47 s | gre |
| 479 | [PetalGust](https://gl-transitions.com/editor/PetalGust) | 0.5\* | 0.5 | 2.86 s | gre |
| 480 | [Pupil](https://gl-transitions.com/editor/Pupil) | 0.5\* | 0.5 | 3.38 s | gre |
| 481 | [Quicksilver](https://gl-transitions.com/editor/Quicksilver) | 0.5\* | 0.5 | 1.69 s | gre |
| 482 | [Reassemble](https://gl-transitions.com/editor/Reassemble) | 0.5\* | 0.5 | 1.34 s | gre |
| 483 | [SandDrift](https://gl-transitions.com/editor/SandDrift) | 0.5\* | 0.5 | 1.41 s | gre |
| 484 | [ScrollWaves](https://gl-transitions.com/editor/ScrollWaves) | 0.5\* | 0.5 | 1.76 s | gre |
| 485 | [SequinStroke](https://gl-transitions.com/editor/SequinStroke) | 0.5\* | 0.5 | 2.08 s | gre |
| 486 | [Shatter](https://gl-transitions.com/editor/Shatter) | 0.5\* | 0.5 | 2.72 s | lbl |
| 487 | [Shoal](https://gl-transitions.com/editor/Shoal) | 0.5\* | 0.5 | 1.08 s | gre |
| 488 | [Slipstream](https://gl-transitions.com/editor/Slipstream) | 0.5\* | 0.5 | 2.30 s | gre |
| 489 | [SpinningTop](https://gl-transitions.com/editor/SpinningTop) | 0.5\* | 0.5 | 2.48 s | gre |
| 490 | [StarTrails](https://gl-transitions.com/editor/StarTrails) | 0.5\* | 0.5 | 2.89 s | gre |
| 491 | [SunDisc](https://gl-transitions.com/editor/SunDisc) | 0.5\* | 0.5 | 1.89 s | gre |
| 492 | [Supergraphic](https://gl-transitions.com/editor/Supergraphic) | 0.5\* | 0.5 | 2.38 s | gre |
| 493 | [ThreeInks](https://gl-transitions.com/editor/ThreeInks) | 0.5\* | 0.5 | 2.53 s | gre |
| 494 | [TidalBands](https://gl-transitions.com/editor/TidalBands) | 0.5\* | 0.5 | 2.53 s | gre |
| 495 | [TileBlast](https://gl-transitions.com/editor/TileBlast) | 0.5\* | 0.5 | 1.73 s | gre |
| 496 | [TonalHills](https://gl-transitions.com/editor/TonalHills) | 0.5\* | 0.5 | 2.32 s | gre |
| 497 | [ToneBurst](https://gl-transitions.com/editor/ToneBurst) | 0.5\* | 0.5 | 3.19 s | gre |
| 498 | [Unstir](https://gl-transitions.com/editor/Unstir) | 0.5\* | 0.5 | 2.06 s | gre |
| 499 | [ViscousFingers](https://gl-transitions.com/editor/ViscousFingers) | 0.5\* | 0.5 | 1.69 s | gre |

## Not measured

These two need an extra picture, which the collection does not include as a standard.

| Effect | Missing |
|---|---|
| DisplacementMap | `uniform sampler2D displacementMap` |
| LumaWipe | `uniform sampler2D luma` |
