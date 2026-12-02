import runpy
from pathlib import Path

import pygame
import pymunk


def test_window_loop_scores_a_ball_crossing_the_sensor(monkeypatch):
    monkeypatch.setenv("SDL_VIDEODRIVER", "dummy")
    monkeypatch.setenv("SDL_AUDIODRIVER", "dummy")
    event_batches = iter([[], [pygame.event.Event(pygame.QUIT)]])
    monkeypatch.setattr(pygame.event, "get", lambda: next(event_batches))
    original_step = pymunk.Space.step
    steps = 0

    def step(space, dt):
        nonlocal steps
        if steps == 0:
            sensor = next(shape for shape in space.shapes if shape.sensor)
            ball = next(shape for shape in space.shapes if isinstance(shape, pymunk.Circle))
            midpoint = (sensor.a + sensor.b) * 0.5
            ball.body.position = sensor.body.local_to_world(midpoint)
        steps += 1
        original_step(space, dt)

    monkeypatch.setattr(pymunk.Space, "step", step)
    namespace = runpy.run_path(str(Path(__file__).with_name("tiktok.py")), run_name="__main__")
    assert steps >= 1
    assert sum(ball.score for ball in namespace["balls"]) == 1
    assert len(namespace["arcs"]) == 5
