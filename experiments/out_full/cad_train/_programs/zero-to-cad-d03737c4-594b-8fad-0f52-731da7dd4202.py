import sand3d as s3d
import math

OUTER_RADIUS = 40.0
INNER_RADIUS = 25.0
BASE_HEIGHT = 15.0
STEP_HEIGHT = 5.0
TOTAL_HEIGHT = BASE_HEIGHT + STEP_HEIGHT
TOOTH_COUNT = 24
TOOTH_WIDTH = 2 * math.pi * OUTER_RADIUS / TOOTH_COUNT * 0.6
TOOTH_HEIGHT = 4.0
SHAFT_HOLE_DIAMETER = 6.0

base = s3d.cylinder("Gear base", 2 * INNER_RADIUS, BASE_HEIGHT)
rim = s3d.at(s3d.cylinder("Gear rim", 2 * OUTER_RADIUS, STEP_HEIGHT), z=BASE_HEIGHT)
s3d.join(base, rim)
s3d.hole(base, SHAFT_HOLE_DIAMETER)
cutters = s3d.at(s3d.box("Tooth cutter", TOOTH_WIDTH, TOOTH_HEIGHT, 2 * TOTAL_HEIGHT), on=s3d.ring(TOOTH_COUNT, OUTER_RADIUS + TOOTH_HEIGHT / 2), z=-TOTAL_HEIGHT / 2)
s3d.cut(base, cutters)