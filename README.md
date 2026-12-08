# DJ Set Planner

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

Plan a DJ set with smooth transitions: store tracks with BPM, key and length, sort by BPM for an energy build, and check harmonic compatibility between neighbours.

## Features

- Track library stored in a simple JSON file
- Sort by BPM for a smooth energy build
- Camelot-wheel key compatibility check per transition
- BPM-jump warnings so no transition is jarring
- Built-in 5-track demo set

## How to Run

```bash
python3 dj_set_planner.py --demo
```

## Example Output

```
Demo DJ Set (sorted by BPM) - 5 track(s), 23.0 min total
  1. Sunrise Groove       118 BPM  key Am   (8A)  4.5 min
  2. Cool Down            120 BPM  key Dm   (7A)  4.0 min
  3. Midnight Drive       122 BPM  key Em   (9A)  5.0 min
  4. Neon Lights          124 BPM  key Bm   (10A)  4.0 min
  5. Peak Hour            128 BPM  key F#m  (11A)  5.5 min
Transitions:
  Sunrise Groove -> Cool Down: BPM +2, keys Am/Dm -> SMOOTH
```

## Author

**Shabd Vyas** — Junior AI Engineer
