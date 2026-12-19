"""Barb-a-Watt -40 dB tap for the tinySA. Claude, 2026-12-18."""
from mims import Page
p = Page(37, 17, seed=21)
p.heading((1.5, 1.0), "BARB-A-WATT -40 dB TAP FOR THE TINYSA", 14)
p.terminal((2, 4), "RF IN", "above")
p.wire([(2, 4), (4, 4)])
p.box((4, 3), 6, 2, label="TANDEM MATCH")
p.wire([(10, 4), (13, 4)])
p.junction((13, 4))
p.text((13, 3.3), "SW1 COMMON", 10, anchor="middle")
p.wire([(13, 4), (16, 4)]); p.arrow((16, 4), 0, label="ANT / 50Ω LOAD")
# tap
p.wire([(13, 4), (13, 6)])
p.resistor((13, 6), (13, 9), "R_{TAP}", "4.7k", side="right")
p.wire([(13, 9), (13, 10.5)])
p.text((13.6, 10.3), "SHORT RG-316", 9)
p.wire([(13, 10.5), (13, 12)])
p.terminal((13, 12), None, "left")
p.text((12.4, 12.3), "SMA", 10, anchor="end")
p.wire([(13, 12), (17, 12)])
p.box((17, 11), 4, 2, label="TINYSA")
p.text((19, 14.2), "50Ω IN", 9, anchor="middle")
# formula
p.text((1.5, 8), "LOSS =", 12)
p.fraction((7.2, 7.75), "50", "4700 + 50", 12)
p.text((1.5, 10.2), "= 0.0105  ->  -39.6 dB*", 12)
p.note((25, 3.5), [
 "R_{TAP} SOLDERED AT THE NODE END:",
 "NO STUB ON THE LINE.",
 "",
 "EXTRA LOAD ON THE LINE: ABOUT 1%.",
 "IN R_{TAP}: ABOUT 16 mW AT 1.5 W.",
 "",
 "NOT J3 OR J5: THEY ARE THE LINE",
 "ITSELF, WITH NO SERIES RESISTOR.",
 "",
 "TRUST CHECK: ADD 10 dB ATTEN.",
 "REAL HARMONICS DROP 10 dB TOO.",
], size=10, lead=0.9)
p.note((1.5, 15.6), ["* CALCULATED. ESTIMATED FROM LITTLE JOE: ABOUT 38 dB AT 7 MHz."], size=9)
p.save("tinysa-tap.svg", crop=True)
