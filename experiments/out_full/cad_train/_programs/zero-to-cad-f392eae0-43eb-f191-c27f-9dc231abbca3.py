import sand3d as s3d
import math

OUTER_DIAMETER = 40.0
HEIGHT = 15.0
WALL_THICKNESS = 2.2
COUNTERSINK_DIAMETER = 5.0
COUNTERSINK_ANGLE = 90.0
CHAMFER_SIZE = 0.5
BOLT_HOLE_DIAMETER = 4.0
BOLT_PATTERN_RADIUS = 12.0
NUM_BOLT_HOLES = 4
POCKET_WIDTH = 6.0
POCKET_LENGTH = 10.0
POCKET_DEPTH = 2.5

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
countersink_depth = (HEIGHT - COUNTERSINK_DIAMETER) / (2 * math.tan(math.radians(COUNTERSINK_ANGLE / 2)))
cutter_extra_depth = WALL_THICKNESS * 2
body = s3d.cylinder("Spacer", OUTER_DIAMETER, HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", inner_radius * 2, HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, COUNTERSINK_DIAMETER, depth=HEIGHT)
sink = s3d.at(s3d.cone("Bottom countersink", HEIGHT, countersink_depth, d2=COUNTERSINK_DIAMETER), z=0)
s3d.cut(body, sink)
s3d.hole(body, BOLT_HOLE_DIAMETER, on=s3d.ring(NUM_BOLT_HOLES, BOLT_PATTERN_RADIUS))
s3d.pocket(body, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH + cutter_extra_depth / 2, on=[s3d.Frame((-10, 0, HEIGHT)), s3d.Frame((10, 0, HEIGHT))])
s3d.chamfer(body, CHAMFER_SIZE, angle=45)
