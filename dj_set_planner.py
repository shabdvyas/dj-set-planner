#!/usr/bin/env python3
"""DJ Set Planner - plan a DJ set with smooth BPM and key transitions.

Add tracks (title, BPM, musical key, length), sort them for a smooth
energy flow, and check which transitions are harmonically compatible.
Pure stdlib, data kept in a JSON file.
"""
import argparse
import json
import os

CAMELOT = {
    "C": "8B", "G": "9B", "D": "10B", "A": "11B", "E": "12B", "B": "1B",
    "F#": "2B", "C#": "3B", "G#": "4B", "D#": "5B", "A#": "6B", "F": "7B",
    "Am": "8A", "Em": "9A", "Bm": "10A", "F#m": "11A", "C#m": "12A",
    "G#m": "1A", "D#m": "2A", "A#m": "3A", "Fm": "4A", "Cm": "5A",
    "Gm": "6A", "Dm": "7A",
}

DEMO_TRACKS = [
    {"title": "Sunrise Groove", "bpm": 118, "key": "Am", "minutes": 4.5},
    {"title": "Midnight Drive", "bpm": 122, "key": "Em", "minutes": 5.0},
    {"title": "Neon Lights", "bpm": 124, "key": "Bm", "minutes": 4.0},
    {"title": "Peak Hour", "bpm": 128, "key": "F#m", "minutes": 5.5},
    {"title": "Cool Down", "bpm": 120, "key": "Dm", "minutes": 4.0},
]


def load(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return []


def save(path, tracks):
    with open(path, "w") as f:
        json.dump(tracks, f, indent=2)


def camelot(key):
    return CAMELOT.get(key, "?")


def compatible(key1, key2):
    """Same Camelot number, adjacent number, or same number across A/B = smooth."""
    c1, c2 = camelot(key1), camelot(key2)
    if c1 == "?" or c2 == "?":
        return False
    n1, n2 = int(c1[:-1]), int(c2[:-1])
    return n1 == n2 or abs(n1 - n2) == 1 or {n1, n2} == {1, 12}


def show_set(tracks, title="DJ Set"):
    print(f"{title} - {len(tracks)} track(s), {sum(t['minutes'] for t in tracks):.1f} min total")
    for i, t in enumerate(tracks, 1):
        print(f"  {i}. {t['title']:20} {t['bpm']} BPM  key {t['key']:4} ({camelot(t['key'])})  {t['minutes']} min")
    print("Transitions:")
    for a, b in zip(tracks, tracks[1:]):
        bpm_diff = b["bpm"] - a["bpm"]
        ok = compatible(a["key"], b["key"])
        verdict = "SMOOTH" if ok and abs(bpm_diff) <= 6 else "WATCH OUT"
        print(f"  {a['title']} -> {b['title']}: BPM {bpm_diff:+.0f}, keys {a['key']}/{b['key']} -> {verdict}")


def main():
    p = argparse.ArgumentParser(description="DJ Set Planner - plan smooth DJ sets.")
    p.add_argument("--demo", action="store_true", help="Show a demo 5-track set")
    p.add_argument("--file", default="dj_set.json", help="JSON file to store the set (default: dj_set.json)")
    p.add_argument("--add", nargs=4, metavar=("TITLE", "BPM", "KEY", "MINUTES"),
                   help="Add a track, e.g. --add 'My Song' 124 Am 4.5")
    p.add_argument("--sort-bpm", action="store_true", help="Sort the set by BPM (smooth energy build)")
    p.add_argument("--show", action="store_true", help="Show the saved set")
    args = p.parse_args()

    if args.demo:
        show_set(sorted(DEMO_TRACKS, key=lambda t: t["bpm"]), "Demo DJ Set (sorted by BPM)")
        return

    tracks = load(args.file)
    if args.add:
        title, bpm, key, minutes = args.add
        tracks.append({"title": title, "bpm": float(bpm), "key": key, "minutes": float(minutes)})
        save(args.file, tracks)
        print(f"Added '{title}' ({bpm} BPM, key {key}, {minutes} min) to {args.file}")
    if args.sort_bpm:
        tracks = sorted(tracks, key=lambda t: t["bpm"])
        save(args.file, tracks)
        print("Set sorted by BPM.")
    if args.show or args.add or args.sort_bpm:
        if tracks:
            show_set(tracks, "Your DJ Set")
        else:
            print(f"No tracks yet in {args.file}. Use --add or --demo.")
    if not (args.demo or args.add or args.sort_bpm or args.show):
        p.print_help()


if __name__ == "__main__":
    main()
