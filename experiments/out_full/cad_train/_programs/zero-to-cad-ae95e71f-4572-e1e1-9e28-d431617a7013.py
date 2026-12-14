import sand3d as s3d
import math

OUTER_RADIUS = 30.0
KNOB_HEIGHT = 15.0
WALL_THICKNESS = 2.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 4.0
SIDE_POCKET_WIDTH = 12.0
SIDE_POCKET_DEPTH = 4.0
PIN_RADIUS = 1.5
PIN_OFFSET = 5.0
FILLET_RADIUS = 1.0
CHAMFER_DEPTH = 0.8

body = s3d.cylinder("Knob", OUTER_RADIUS * 2, KNOB_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", (OUTER_RADIUS - WALL_THICKNESS) * 2, KNOB_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(body, s3d.at(boss, z=WALL_THICKNESS))
pocket = s3d.box("SidePocket", SIDE_POCKET_DEPTH, OUTER_RADIUS * 2, SIDE_POCKET_WIDTH)
pocket = s3d.at(pocket, x=OUTER_RADIUS - SIDE_POCKET_DEPTH / 2, y=-OUTER_RADIUS, z=KNOB_HEIGHT / 2 - SIDE_POCKET_WIDTH / 2)
s3d.cut(body, pocket)
pin = s3d.cylinder("PinCutter", PIN_RADIUS * 2, KNOB_HEIGHT + 2)
pin = s3d.at(pin, x=PIN_OFFSET)
s3d.cut(body, pin)
s3d.soften(body, FILLET_RADIUS, angle=30)