import sand3d as s3d
import math

GEAR_DIAMETER = 70.0
GEAR_TOOTH_DEPTH = 5.0
NUM_TEETH = 30
GEAR_THICKNESS = 15
ARRAY_RADIUS = NUM_TEETH
ARRAY_START_ANGLE = GEAR_DIAMETER / 2 - GEAR_TOOTH_DEPTH / 2
ARRAY_SWEEP_ANGLE = 0
ARRAY_COUNT = 360
POCKET_WIDTH = GEAR_TOOTH_DEPTH
POCKET_HEIGHT = 8
BOOLEAN_EXTRA_DEPTH = GEAR_TOOTH_DEPTH / 50

pocket_angle = math.radians(ARRAY_START_ANGLE)
pocket_y = ARRAY_RADIUS * math.cos(pocket_angle)
pocket_z = ARRAY_RADIUS * math.sin(pocket_angle)
gear = s3d.at(s3d.extrude("gear", s3d.circle(GEAR_DIAMETER), GEAR_THICKNESS), ry=90, x=-GEAR_THICKNESS / 2, z=GEAR_DIAMETER / 2)
cutter_depth = GEAR_TOOTH_DEPTH + BOOLEAN_EXTRA_DEPTH
cutter = s3d.box("pocket_cutter", cutter_depth, POCKET_WIDTH, POCKET_HEIGHT)
cutter = s3d.at(cutter, x=GEAR_THICKNESS / 2 - GEAR_TOOTH_DEPTH / 2 + BOOLEAN_EXTRA_DEPTH / 2, y=pocket_y, z=pocket_z + GEAR_DIAMETER / 2)
s3d.cut(gear, cutter)