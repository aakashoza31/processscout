import sand3d as s3d

OVERALL_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
BOTTOM_THICKNESS = 4.0
PULL_WIDTH = 30.0
PULL_HEIGHT = 10.0
PULL_DEPTH = 6.0
FILLET_RADIUS = 4.0
CHAMFER_SIZE = 1.0
HOLE_DIAMETER = 8.0
HOLE_OFFSET = 20.0

outer_radius = OVERALL_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
cap = s3d.revolve("Cap", [(outer_radius - CHAMFER_SIZE, 0), (outer_radius, CHAMFER_SIZE), (outer_radius, CAP_HEIGHT), (inner_radius, CAP_HEIGHT), (inner_radius, BOTTOM_THICKNESS + CHAMFER_SIZE), (inner_radius + CHAMFER_SIZE, BOTTOM_THICKNESS), (outer_radius - CHAMFER_SIZE, BOTTOM_THICKNESS)])
pull = s3d.at(s3d.box("FingerPull", PULL_DEPTH, PULL_WIDTH, PULL_HEIGHT), x=outer_radius - WALL_THICKNESS / 2 - PULL_DEPTH / 2, z=CAP_HEIGHT - PULL_HEIGHT)
s3d.join(cap, pull)
hole_depth = WALL_THICKNESS + 2
cutter_depth = hole_depth * 2
for_x = outer_radius - WALL_THICKNESS / 2
cutter_a = s3d.at(s3d.cylinder("MountingHoleCutter", HOLE_DIAMETER, cutter_depth), x=for_x, rx=90, z=CAP_HEIGHT / 2)
cutter_b = s3d.at(s3d.cylinder("MountingHoleCutter", HOLE_DIAMETER, cutter_depth), x=-for_x, rx=90, z=CAP_HEIGHT / 2)
s3d.cut(cap, cutter_a, cutter_b)