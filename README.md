# Satisfying Balls simulation

A Pygame animation in which two simulated balls leave colored trails and interact with rotating arcs. Pymunk calculates collisions. Passing through a gap scores a point, clears that arc, and spawns another.

## Run locally

Use Python 3.12 and a desktop display.

```sh
python -m pip install -r requirements.txt
python tiktok.py
```

Close the window to quit. The starting arc rotation is randomized between runs.

## Test

Install pytest and run `python -m pytest -q`. The test uses SDL's dummy drivers, moves a ball through an arc sensor, and verifies scoring and replacement. The existing video is a demonstration.
