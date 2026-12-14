import sand3d as s3d
import math
OUTER_DIAMETER = 80.0
WALL_THICKNESS = 4.0
HOUSING_HEIGHT = 40.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 20.0
SLOT_CENTER_Y = 15.0
SLOT_DEPTH = WALL_THICKNESS + 0.5
BOSS_DIAMETER = 30.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
FILLET_RADIUS = 2.0
CHAMFER_DISTANCE = 1.0
housing = s3d.cylinder("housing", OUTER_DIAMETER, HOUSING_HEIGHT)
cavity = s3d.at(s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, HOUSING_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(housing, cavity)
slot = s3d.at(s3d.box("slot", SLOT_DEPTH + WALL_THICKNESS, SLOT_WIDTH, SLOT_HEIGHT), x=OUTER_DIAMETER / 2 - SLOT_DEPTH / 2, y=SLOT_CENTER_Y, z=(HOUSING_HEIGHT - SLOT_HEIGHT) / 2)
s3d.cut(housing, slot)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=HOUSING_HEIGHT)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(housing, boss)
s3d.hole(housing, HOLE_DIAMETER, depth=BOSS_HEIGHT + 2, on=s3d.Frame((0, 0, HOUSING_HEIGHT + BOSS_HEIGHT)))
s3d.chamfer(housing, CHAMFER_DISTANCE, angle=30)