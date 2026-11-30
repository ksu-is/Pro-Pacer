"""RACE SPLIT PLANNER
Enter in your average race pace and a course's elevation profile. This will print a mile-by-mile
split guide. Hills will slow you down, downhills will speed you up while also saving energy and
accounting for braking. Splits are balanced so overall average still equals the pace you entered.
 """

import math

## settings are tunable: seconds added/removed per 100ft of elevation change

UPHILL_SEC = 12     ## climbing costs time
DOWNHILL_SEC = 6    ## descending helps, but less than climbing hurts

## COURSE DATA
## distance is in miles
## elevation has one number per mile (last number covers partial final mile): net ft gained (+) or lost (-)
COURSES = {
    "Peachtree Road Race 10K": {"distance": 6.2,
    "elevation": [25, -75, -112, 72, 48, -10, -46],
    },
    "Publix Half Marathon": {"distance": 13.1,
    "elevation": [46, -57, 0, -24, 46, -18, -66, -54, 108, -62, 68, 62, -56, -1], },
    "Polar Bear 5K": {"distance": 3.1,
    "elevation": [-3, 3, -15, 6], },  
}

def parse_pace(text):
    """Turns 00:00 mile pace format into seconds"""
    minutes, seconds = text.strip().split(":")
    return int(minutes) * 60 + int(seconds)

def format_time(total_seconds):
    """Turn seconds into 00:00 (or 0:00:00 for long times)"""
    total_seconds = round(total_seconds)
    hours, rest = divmod(total_seconds, 3600)
    minutes, seconds = divmod(rest, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{seconds:02d}"
    return f"{minutes}:{seconds:02d}"

def adjustment(elv_change):
    """Seconds to add (or deduct) for a mile's elevation change"""
    if elv_change >= 0:
        return (elv_change / 100) * UPHILL_SEC
    return (elv_change / 100) * DOWNHILL_SEC

def build_splits(pace_sec, distance, elevation):
    """Returns a list of (segment_length, segment_time_sec)"""
    lengths = []
    remaining = distance
    for _ in elevation:
        length = min(1.0, remaining)
        lengths.append(length)
        remaining -= length

    ## Flat-pace time plus hill adjustment for each mile
    raw_times = [
        length * pace_sec + adjustment(change)
        for length, change in zip(lengths, elevation)
    ]

    ## Spreads leftover difference so total matches goal pace
    target_total = pace_sec * distance
    shift_per_mile = (sum(raw_times) - target_total) / distance
    return [(length, t - shift_per_mile * length)
            for length, t in zip(lengths, raw_times)]

def main():
    print("=== RACE SPLIT PLANNER ===\n")
    names = list(COURSES)
    for i, name in enumerate(names, start = 1):
        print(f"{i}. {name}")
    choice = int(input("\nPick a course number: ")) - 1
    course = COURSES[names[choice]]






