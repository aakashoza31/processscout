import sand3d as s3d
import math

GEAR_THICKNESS = 30.0
CONE_ANGLE_DEG = 30.0
ROOT_DIAMETER = 50.0
STEP_HEIGHT = 8.0
STEP_DEPTH = 5.0
TOOTH_WIDTH = 10.0
TOOTH_DEPTH = 3.0

root_radius = ROOT_DIAMETER / 2
outer_radius = root_radius + GEAR_THICKNESS * math.tan(math.radians(CONE_ANGLE_DEG))
gear = s3d.revolve("gear", [
    (root_radius, 0),
    (outer_radius, GEAR_THICKNESS - STEP_HEIGHT),
    (outer_radius + STEP_DEPTH, GEAR_THICKNESS - STEP_HEIGHT),
    (outer_radius + STEP_DEPTH, GEAR_THICKNESS),
    (root_radius, GEAR_THICKNESS),
])
tooth_extrusion = GEAR_THICKNESS + 1
cutter = s3d.at(s3d.box("single_tooth_cutter", TOOTH_DEPTH, TOOTH_WIDTH, tooth_extrusion), x=outer_radius + TOOTH_DEPTH / 2)
s3d.cut(gear, cutter)