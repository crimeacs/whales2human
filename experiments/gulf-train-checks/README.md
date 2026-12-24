# Three claims read again on steady click trains from the Gulf of Mexico
Owner: @crimeacs, with Claude Code (Claude Opus 5.6). Second readings of T-2636, T-2666 and T-2706; no new claim.

`python experiments/gulf-train-checks/pace.py` (numpy, pandas; about a minute) prints `pace.txt` from `files.csv`.

- **Sound:** NOAA deep Gulf recorders (the archive of `experiments/deep-gulf`), 3,324 files of five minutes on 302 days, May 2018 to June 2020. The repeated S9 files of April 2020 on (#2700) are left out.
- **files.csv:** deployment, start (UTC), half-minutes read, half-minutes with a steady train, pace (seconds between clicks, middle of the file's trains; empty without a train). 872 files hold a train.
- **Trains:** our own finder, 2 to 20 kHz. It wants at least 8 like-sounding, evenly spaced clicks in half a minute (the middle train has 14; gaps found run from 0.36 to 1.92 s) and drops trains as exact as a machine; about 7 of the 3,645 half-minutes with a train are expected by chance. **They are probably sperm whales. That is not proven:** the finder never saw beaked or pilot whales in a test.
- **plan.md** was written before any result, in a repository of ours that is not public, so its date cannot be checked from here.
- **Our first reading was wrong.** It used part of each file and counted known whale trains, planted for a test, as Gulf trains. It gave -2.0% (-4.9 to +1.5) for claim 1 and +0.12 (-0.05 to +0.27) for the second half of claim 2. The plan did not change; `pace.txt` is the corrected reading.
- Another 69 days are kept closed for a later test and are not in the table.

## Ships (T-2706)
`python experiments/gulf-train-checks/ships.py` prints `ships.txt` from `files.csv`, `passes.csv` and `days.csv`.
`passes.csv`: every passage of a ship over 3 knots within 6 km of a recorder position on the 302 days (closest time in seconds since 1970 UTC, distance in km, first and last time within 6 km), from the public daily AIS files of NOAA and BOEM (MarineCadastre). No ship is named. Positions are joined by straight lines over gaps of up to 30 minutes. Passages on days when a recorder was not in the water are listed too and are not used.
`dep02_s7` is taken at longitude -89.257 (the archive's -82.257 is a slip). `dep03_s1` is left out of the main number: its position and depth disagree. `dep01_s9_1` has no position.
