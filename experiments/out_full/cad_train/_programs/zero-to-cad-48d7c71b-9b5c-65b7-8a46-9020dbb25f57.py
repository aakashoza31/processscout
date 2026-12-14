import sand3d as s3d
import math

OUTER_RADIUS = 40
WALL_THICKNESS = 4
RING_HEIGHT = 10
FLANGE_EXTRA = 5
FLANGE_HEIGHT = 2
BOSS_RADIUS = 12
BOSS_HEIGHT = 8
HOLE_DIAMETER = 5
HOLE_PATTERN_RADIUS = 28
HOLE_COUNT = 9
CHAMFER_DIST = 0.8

body = s3d.cylinder("Spacer", OUTER_RADIUS * 2, RING_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, RING_HEIGHT - WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
flange = s3d.at(s3d.cylinder("flange", (OUTER_RADIUS + FLANGE_EXTRA) * 2, FLANGE_HEIGHT), z=RING_HEIGHT)
s3d.join(body, flange)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(body, boss)
hole_spacing = HOLE_PATTERN_RADIUS
s3d.hole(body, HOLE_DIAMETER, depth=RING_HEIGHT + FLANGE_HEIGHT + 2, on=s3d.grid(HOLE_COUNT, 1, hole_spacing))
s3d.chamfer(body, CHAMFER_DIST, angle=30)