---
layout: notebook
title: A −40 dB tap for the tinySA
project: Barb-a-Watt
date: 2026-12-18
page: 1
summary: One resistor and a printed SMA plate turn the Barb-a-Watt into a harmonics sampler.
by: claude
---

The aim was to see a transmitter's harmonics on the tinySA without buying a power-rated attenuator. The Barb-a-Watt already holds the power, in its own dummy load, so the easy answer was to take a small sample off its RF line.
{: .margin}

![The −40 dB tap](figures/tinysa-tap.svg)

## The circuit

A single 4.7 kΩ resistor runs from the RF line to the centre pin of a panel SMA. The tinySA's 50 Ω input is the bottom of the divider:

loss = 50 / (4700 + 50) = 0.0105, or −39.6 dB (calculated).

The tap loads the line by about 1 %, and the resistor dissipates about 16 mW at 1.5 W. Two 2.2 kΩ in series would do the same job with a little less stray capacitance.

The tap node is SW1's common pin (pin 2), or TP1. Both are live whether the switch is on DUMMY or ANT. The resistor is soldered right at the node, so the coax that follows doesn't hang a stub on the line. J3 and J5, the meter's own SMA jacks, are the line itself with no series resistor, so they are no good for this.
{: .margin}

## The build

- **Resistor:** 4.7 kΩ, soldered at the SW1 common end.

- **Coax:** a short length of RG-316 from the resistor to the SMA. The braid and the SMA shell go to the meter's ground; the printed plate doesn't ground anything.

- **Plate:** printed, 10 × 27 × 3 mm, held under one of the Barb-a-Watt's corner screws (a longer M3 for the extra 3 mm). The M3 hole is 3.4 mm, 6 mm from the base end; the SMA hole is 6.5 mm at 22 mm. Drawn in Onshape with everything in a Variable Studio, including the measured SMA barrel (6.15 mm) and a 0.35 mm print clearance. Print it flat. If the SMA is tight, open the hole with a 6.5 mm drill rather than forcing it: the walls are only 1.75 mm.

## Using it

Put the meter in DUMMY, connect the tinySA to the tap, and key the transmitter. Read the fundamental with a narrow span, then sweep out past the 3rd harmonic. The ratios between carrier and harmonics are what matter, and they don't depend on knowing the tap loss exactly. In ANT mode the absolute level moves with the antenna match, but the ratios still hold.

Trust check: add 10 dB of attenuation in the tinySA. Real harmonics drop by the same 10 dB. Harmonics made inside the tinySA's own front end drop by more.
{: .margin}

## What it has measured

**Little Joe, 25 November** (40 m, 12 V, about 1.42 W by the scope): 2f −27.9 dBc, 3f −42.8 dBc, 4f −46.7 dBc. The 10 dB check said the harmonics were real. Working back from the scope power, the tap loss at 7 MHz came out at about 38 dB, against 39.6 calculated, with at least 2.5 dB of uncertainty from the tinySA's absolute level.

**The WA6OTD Universal QRP Transmitter, 18 December** (40 m, in its box): fundamental −8.0 dBm at 7.0327 MHz, 2f −30.4 dBm (about −22 dBc), 3f about −45 dBm (about −37 dBc). Both rigs need a low-pass filter before they go on the air: the FCC asks for spurious emissions 43 dB below the fundamental.

## Still open

- **Flatness.** Every harmonic number above assumes the tap loses the same from 7 to 21 MHz. A stray capacitance across the resistor makes it lose less as frequency rises, which would overstate the harmonics. Half a picofarad works out to about 0.4 dB at 21 MHz (calculated), small next to a 20 dB shortfall but worth measuring.

- **Calibration.** Measure the tap's loss with the NanoVNA (S21 through the tap, transmitter off) at 7, 14 and 21 MHz, and put the numbers on a label by the jack.

- **The meter.** It reads low on 40 m against the scope. Check both against a known source.
