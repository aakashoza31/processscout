import sand3d as s3d

OUTER_RADIUS = 15.0
SPACER_HEIGHT = 20.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
HOLE_DIAMETER = 2.5
HOLE_DEPTH = 5.0
HOLE_MARGIN = 3.0
HOLE_COUNT = 6
TOP_CHAMFER = 0.8
CUTTER_EXTRA_DEPTH = 0.2

lower = s3d.cylinder("Spacer", 2 * (OUTER_RADIUS + RIB_THICKNESS), RIB_HEIGHT)
upper_height = SPACER_HEIGHT - RIB_HEIGHT
upper = s3d.at(s3d.cylinder("UpperSection", 2 * OUTER_RADIUS, upper_height), z=RIB_HEIGHT)
s3d.join(lower, upper)
cutters = s3d.at(s3d.cylinder("HoleCutter", HOLE_DIAMETER, HOLE_DEPTH + CUTTER_EXTRA_DEPTH), x=HOLE_DEPTH / 2, ry=90, on=s3d.ring(HOLE_COUNT, OUTER_RADIUS - HOLE_MARGIN))
s3d.cut(lower, cutters)
s3d.chamfer(lower, TOP_CHAMFER, edges="top", angle=45)
