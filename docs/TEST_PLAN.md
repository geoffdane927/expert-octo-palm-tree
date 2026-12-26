# Prototype verification plan

Record PCB revision, schematic revision, instrument, setup, ambient temperature, battery chemistry and measured results for each test.

## Power and battery
- Test fresh/depleted alkaline and fresh/depleted NiMH pairs.
- Record battery voltage/current, boost output, ripple and transient droop at idle and maximum audio load.
- Verify startup at the lowest intended battery voltage and check converter temperature.
- Measure OFF-state current and runtime using a repeatable sound/effect duty cycle.
- Verify reverse battery insertion cannot cause damage or heating.

## Oscillator and keyboard
- Measure all 20 notes with a frequency counter or audio analyser after warm-up.
- Record target frequency, measured frequency and cents error.
- Adjust global tuning first, then individual notes; repeat the full sweep.
- Release target: every note within ±10 cents at room temperature, with no missed notes, double notes or unstable idle oscillation.
- Repeat at intended temperature and battery endpoints.
- Test adjacent-key transitions, slow stylus movement, contact bounce and long holds.

## Audio and effects
- Measure output noise with the input shorted and with the stylus idle.
- Check converter tones and BBD clock feedthrough at minimum and maximum effect settings.
- Measure response, THD+N and clipping into 32 Ω and 64 Ω dummy loads.
- Check for sustained oscillation with every control at both extremes.
- Verify bounded delay feedback and smooth chorus/phaser/drive control ranges.
- Measure headphone-jack DC offset and startup/shutdown pop level.

## Mechanical and usability
- Verify all 20 pads are reachable with the wired stylus.
- Test key finish wear, oxidation and contact reliability after repeated play.
- Check pot feel/direction, switch access, jack retention, strain relief and battery replacement.
- Confirm no metal part can short the battery or exposed key pads.

## Manufacturing release criteria
A release candidate requires a complete schematic/netlist, routed copper, reviewed ERC/DRC reports with zero errors, verified footprints, sourceable BOM, fabrication outputs, assembly drawing, enclosure fit, measured test results and an extended play test. Any post-test design change requires an impact review and appropriate retest.
