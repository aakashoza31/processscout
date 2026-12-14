import sand3d as s3d
import math

PLATE_HALF_X = 107.56
PLATE_HALF_Y = 105.06
PLATE_DEPTH = 50.8
BOSS_BASE_RADIUS = 53.13
BOSS_HEIGHT = 50.8
BOSS_DRAFT_ANGLE = 10
HOLE_TOP_RADIUS = 18.45
HOLE_DEPTH = 25.4
HOLE_DRAFT_ANGLE = 3

plate = s3d.box("Plate", 2 * PLATE_HALF_X, 2 * PLATE_HALF_Y, PLATE_DEPTH)
boss = s3d.extrude("Boss", s3d.circle(2 * BOSS_BASE_RADIUS), BOSS_HEIGHT, taper=BOSS_DRAFT_ANGLE, on=plate.face("top"))
part = s3d.join(plate, boss)
s3d.hole(part, 2 * HOLE_TOP_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, PLATE_DEPTH + BOSS_HEIGHT)))